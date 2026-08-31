from UserInfo import UserInfo
from fastapi import Cookie, Depends, HTTPException, status
def validate_token(request: Request ) -> bool:
    request_token = request.cookies.get("auth-cookie")
    if not request_token:
         raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"message": message, "login_url": build_login_url()},
        ) 
    else:
        get_user_info = get_user_info_from_token(request_token)  

def get_user_info_from_token(token: str) -> UserInfo:
  
    return UserInfo(username="example_user", email="", first_name="Example", last_name="User", role="user")  # Placeholder implementation)
def build_login_url() -> str:
    return env.get("LOGIN_URL", "https://example.com/login")