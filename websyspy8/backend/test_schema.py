from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import models, schemas

db = SessionLocal()
try:
    user = db.query(models.User).filter(models.User.username == 'admin').first()
    print(f'User: {user.username}')
    
    # Test UserResponse serialization
    try:
        user_response = schemas.UserResponse.model_validate(user)
        print(f'UserResponse OK: {user_response.real_name}')
    except Exception as e:
        import traceback
        print(f'UserResponse Error: {type(e).__name__}: {e}')
        traceback.print_exc()
    
    # Test Token creation
    try:
        token_data = {
            "access_token": "test_token",
            "token_type": "bearer",
            "user": schemas.UserResponse.model_validate(user)
        }
        print('Token creation OK')
    except Exception as e:
        import traceback
        print(f'Token Error: {type(e).__name__}: {e}')
        traceback.print_exc()
        
except Exception as e:
    import traceback
    print(f'Error: {type(e).__name__}: {e}')
    traceback.print_exc()
finally:
    db.close()
