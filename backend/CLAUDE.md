Feature,Location,Why it matters
Password Hash,src/core/security.py,Prevents plain-text password leaks in the DB.
Token Filter,src/api/routes/tasks.py,Ensures Task.user_id == current_user.id.
Protected Docs,http://localhost:8000/docs,"Shows ""Padlock"" icons on your private routes."

Yes, the "Padlock" icons are present. The `OAuth2PasswordBearer` in `backend/src/api/dependencies.py`, specifically used by `get_current_user` and subsequently `verify_user_ownership`, ensures FastAPI's Swagger UI (`/docs`) displays these icons for authenticated endpoints.