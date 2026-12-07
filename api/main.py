import os
import secrets
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from fastapi.staticfiles import StaticFiles

from api.config import settings
from api.router.router_backtest import router_backtest
from api.router.router_drawdowns import router_drawdowns
from api.router.router_equities import router_equities
from api.router.router_log_events import router_log_events
from api.router.router_prices import router_prices
from api.router.router_statistics import router_statistics
from api.router.router_summary import router_summary
from api.router.router_trades import router_trades

security = (
    HTTPBasic()
)  # extracts the username and password from the incoming HTTP request


def authenticate(
    credentials: Annotated[HTTPBasicCredentials, Depends(security)],
) -> None:
    """checks whether the password and user supplied by the client
    match the password and user set on the server.

    Args:
        credentials (HTTPBasicCredentials): password and user supplied by the client

    Raises:
        HTTPException: the error response sent to the client if authentication fails
    """
    if settings.BACKTESTER_USER is None or settings.BACKTESTER_PASSWORD is None:
        raise HTTPException(
            status_code=401,
            detail="Incorrect password",
            headers={"WWW-Authenticate": "Basic"},
        )

    username_http_request: str = credentials.username
    username_http_request_bytes: bytes = username_http_request.encode("UTF-8")
    correct_username_str: str = settings.BACKTESTER_USER
    correct_username_bytes: bytes = correct_username_str.encode("UTF-8")
    is_username = secrets.compare_digest(
        username_http_request_bytes, correct_username_bytes
    )

    password_http_request: str = credentials.password
    password_http_request_bytes: bytes = password_http_request.encode("UTF-8")
    correct_password_str: str = settings.BACKTESTER_PASSWORD
    correct_password_bytes: bytes = correct_password_str.encode("UTF-8")
    is_password = secrets.compare_digest(
        password_http_request_bytes, correct_password_bytes
    )

    if not (is_username and is_password):
        raise HTTPException(
            status_code=401,
            detail="Incorrect password",
            headers={"WWW-Authenticate": "Basic"},
        )


app = FastAPI()


@app.middleware("http")
async def authentication_middleware(request: Request, call_next) -> Response:
    """If authentication succeeds it forwards the original HTTP request
    to the next middleware, API endpoint or mounted application.
    If authentication fails it returns a 401 Unauthorized response without forwarding the request

    Args:
        request (Request): the original HTTP request
        call_next : passes the request to the next middleware or the intended endpoint

    Returns:
        Response: object containing the result of processing the incoming HTTP request
    """
    if settings.BACKTESTER_PASSWORD is None:
        return await call_next(request)  # no password configured: login is off
    try:
        credentials = await security(
            request
        )  # Extracts the user and password supplied by the client from the incoming HTTP request
        if credentials is None:  # HTTPBasic only returns None when auto_error=False
            raise HTTPException(
                status_code=401,
                detail="Not authenticated",
                headers={"WWW-Authenticate": "Basic"},
            )
        authenticate(credentials)  # tries to validate the authentication
    except HTTPException as e:
        return JSONResponse(
            status_code=e.status_code, content={"detail": e.detail}, headers=e.headers
        )
    response = await call_next(
        request
    )  # call_next allows the request to continue through the application after authentication succeeds
    return response


app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_methods=["*"],
)

# run it through a separate API Router object
app.include_router(router_backtest)
app.include_router(router_summary)
app.include_router(router_trades)
app.include_router(router_log_events)
app.include_router(router_equities)
app.include_router(router_drawdowns)
app.include_router(router_prices)
app.include_router(router_statistics)

# dist/ only exists in the Docker container, not on the local machine or in the CI
# contains all the static html, css, js files to build the dashboard in the browser
# FastAPI sends dist/index.html when the browser asks the app for "/" (html=True)
if os.path.isdir("dist"):
    app.mount(path="/", app=StaticFiles(directory="dist", html=True), name="dashboard")
