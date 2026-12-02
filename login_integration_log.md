# Login system integration: work log

Project: `ClimaGetterClaude.py`, a console weather client that uses WeatherAPI and reads its token (`token_weather_api`) from `.env`.

---

## 1. Request: add an encrypted login

> please help me integrate an encrypted login system onto this

**Starting point:** a single script with an `APIClima` class, an `ErrorAPIClima` exception, and a `main()` loop that asks for a place and prints the weather. It had no access control. `main()` was called at import time, and `APIClima` was created at module level with whatever `os.getenv("token_weather_api")` returned, including `None`.

### Decisions

| Decision | Reason |
|---|---|
| Passwords are **hashed**, not encrypted | Encryption can be reversed with the key. A hash can't, so a leaked file doesn't expose passwords. |
| `hashlib.scrypt` with a random 16-byte salt per user | It is in Python's standard library (no new dependency) and is deliberately slow and memory-hungry, which makes brute force expensive. |
| Scrypt parameters (`n`, `r`, `p`) stored with each user | Cost can be raised later without breaking existing accounts. |
| `hmac.compare_digest` for the comparison | Constant-time comparison. |
| Same error message for "unknown user" and "wrong password", plus a dummy hash for unknown users | Prevents learning which usernames exist from the message or from response time. |
| Lock a username for 60 s after 5 failed attempts | Slows online guessing. Kept in memory, so it resets when the program restarts. |
| `getpass` for password entry | The password is not shown on screen. |
| Users stored in `usuarios.json`, written to a temp file and then replaced | Avoids leaving a half-written file. |
| Login code in its own module, `autenticacion.py` | Keeps the weather code unchanged and the auth code reusable. |

### Files created

- `autenticacion.py`: registration, login, lockout and the console menu.
- `ClimaGetterClaude.py`: the original script, integrated with the login flow.

### Changes to the original script

- Import `autenticacion` and call `autenticacion.menu_acceso()` before any weather query.
- The weather loop moved into `sesion_clima(api_clima, usuario)`. Typing `exit` now closes the session and returns to the access menu.
- `main()` is guarded with `if __name__ == "__main__":`.
- The API client is created inside `main()` after checking that the token exists. A missing token now prints a message instead of crashing.
- An empty place name asks again instead of calling the API.

### Flow

1. Access menu: log in, create account, or exit.
2. After a successful login, the weather loop starts.
3. `exit` closes the session and returns to the access menu. "Salir" in the menu ends the program.

### Test log

Run against `autenticacion.py` with a temporary users file (the weather API itself could not be called from the test environment, because it has no network access):

```
registered; file keys: ['sal', 'hash', 'n', 'r', 'p']
password stored in plain text? False
login ok -> ivan
wrong password -> Usuario o contraseña incorrectos
unknown user   -> Usuario o contraseña incorrectos
5th failure    -> Usuario o contraseña incorrectos
locked, even with right password -> Demasiados intentos fallidos. Espere 60 s
register('Ivan', 'otraclave123') -> Ese usuario ya existe
register('a', 'clave-segura-123') -> El usuario debe tener entre 3 y 30 caracteres: letras, números, '.', '_' o '-'
register('bob', 'corta') -> La contraseña debe tener al menos 8 caracteres
register('bob', 'bob') -> La contraseña debe tener al menos 8 caracteres
ClimaGetterClaude.py compiles
```

What this shows:

- The password does not appear in the stored file; only the salt, hash and scrypt parameters do.
- Login normalizes the username (`" IVAN "` becomes `ivan`).
- A wrong password and an unknown user give the same message.
- The fifth failure triggers the lockout, and even the correct password is refused while it lasts.
- Duplicate users, invalid usernames and short passwords are rejected at registration.

Not tested: the full interactive program with the real weather API.

### Notes

- Add `usuarios.json` and `.env` to `.gitignore`. Hashes and the API key should not be committed.
- Run the program in a real terminal. Some IDE consoles cannot hide `getpass` input.
- Password rules (minimum 8 characters, not equal to the username) and the lockout values are constants at the top of `autenticacion.py`.

---

## 2. Request: a version without account creation

> make an extra file which is ClimaGetterClaude.py but without the ability to create an account

### What was done

- `autenticacion.menu_acceso()` got a `permitir_registro` option, default `True`, so the original script behaves exactly as before.
- With `permitir_registro=False` the menu shows only "1. Iniciar sesión" and "2. Salir", and option 2 can never reach the registration code.
- New file `ClimaGetterClaude_sin_registro.py`, created from `ClimaGetterClaude.py` with a single line changed.

Difference between the two scripts:

```
95c95
<             usuario = autenticacion.menu_acceso()  # None si la persona elige salir
---
>             usuario = autenticacion.menu_acceso(permitir_registro=False)  # None si elige salir
```

### Test log

Menu tested with simulated input:

```
--- sin registro: opción 2 = salir, no crea cuenta
=== Acceso ===
1. Iniciar sesión
2. Salir
resultado: None
--- sin registro: opción 3 inválida, luego login
=== Acceso ===
1. Iniciar sesión
2. Salir
Opción inválida
=== Acceso ===
1. Iniciar sesión
2. Salir
Bienvenido, ivan
resultado: ivan
usuarios guardados: ['ivan']
--- con registro (comportamiento anterior): opción 3 = salir
=== Acceso ===
1. Iniciar sesión
2. Crear cuenta
3. Salir
resultado: None
```

### Notes

- Both scripts share the same `usuarios.json`, so keep them in the same folder.
- Accounts must be created beforehand with the full version (`ClimaGetterClaude.py`).
- `registrar_usuario()` still exists in `autenticacion.py`. The limit applies to the menu, not to anyone who can edit or call the code. Moving registration into a separate admin-only script would close that gap.

---

## Final file list

| File | Purpose |
|---|---|
| `autenticacion.py` | Hashing, registration, login, lockout, access menu |
| `ClimaGetterClaude.py` | Weather client with login and account creation |
| `ClimaGetterClaude_sin_registro.py` | Same client, login only |
| `usuarios.json` | Created at runtime. Holds salts and hashes (keep out of git) |
