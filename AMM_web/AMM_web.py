"""Contains the pages and routes for the AMM web application."""

import reflex as rx

from AMM_web.auth_state import AuthState
from AMM_web.pages import (
    about,
    contact,
    dashboard,
    index,
    login,
    privacy,
    search,
    signup,
    terms,
    track_detail,
    album_detail,
    person_detail,
    file_detail,
    label_detail,
    track_edit,
    album_edit,
    person_edit,
    file_edit,
    label_edit,
    admin_system,
    admin_users
)
from AMM_web.state.library_state import LibraryState
from AMM_web.state.track_state import TrackState
from AMM_web.state.album_state import AlbumState
from AMM_web.state.person_state import PersonState
from AMM_web.state.file_state import FileState
from AMM_web.state.label_state import LabelState
from AMM_web.state.server_state import ServerState
from AMM_web.routes import (
    HOME_ROUTE,
    ABOUT_ROUTE,
    CONTACT_ROUTE,
    LOGIN_ROUTE,
    SIGNUP_ROUTE,
    TERMS_ROUTE,
    DASHBOARD_ROUTE,
    PRIVACY_ROUTE,
    SEARCH_ROUTE,
    ADMIN_USERS_ROUTE,
    ADMIN_SYSTEM_ROUTE,
    TRACK_DETAIL_ROUTE,
    ALBUM_DETAIL_ROUTE,
    PERSON_DETAIL_ROUTE,
    FILE_DETAIL_ROUTE,
    LABEL_DETAIL_ROUTE,
    TRACK_EDIT_ROUTE,
    ALBUM_EDIT_ROUTE,
    PERSON_EDIT_ROUTE,
    FILE_EDIT_ROUTE,
    LABEL_EDIT_ROUTE,
)

theme = {
    "colors": {
        "detail_border": "#E2E8F0",
        "detail_bg": "white",
        "detail_header_bg": "#F8FAFC",
    },
    "radii": {
        "detail": "10px",
    },
    "space": {
        "detail": "0.75em",
        "detail_section": "1.25em",
    },
}
app = rx.App(theme=theme)

# public pages
app.add_page(index, HOME_ROUTE, on_load=ServerState.check_server)
app.add_page(about, ABOUT_ROUTE, on_load=ServerState.check_server)
app.add_page(signup, SIGNUP_ROUTE, on_load=ServerState.check_server)
app.add_page(privacy, PRIVACY_ROUTE, on_load=ServerState.check_server)
app.add_page(terms, TERMS_ROUTE, on_load=ServerState.check_server)
app.add_page(login, LOGIN_ROUTE, on_load=ServerState.check_server)

# behind authentication
app.add_page(contact, CONTACT_ROUTE, on_load=ServerState.check_server)
app.add_page(
    dashboard,
    DASHBOARD_ROUTE,
    on_load=[
        ServerState.check_server,
        LibraryState.load_library(access_token=AuthState.access_token), # Load the user's library when the dashboard page is accessed
    ],
)
app.add_page(search, SEARCH_ROUTE, on_load=ServerState.check_server)

# admin pages
app.add_page(admin_users, ADMIN_USERS_ROUTE, on_load=ServerState.check_server)
app.add_page(admin_system, ADMIN_SYSTEM_ROUTE, on_load=ServerState.check_server)

# dynamic pages
app.add_page(
    track_detail,
    TRACK_DETAIL_ROUTE,
    on_load=[
        ServerState.check_server,
        TrackState.load_from_route(AuthState.access_token),
    ],
)
app.add_page(
    album_detail,
    ALBUM_DETAIL_ROUTE,
    on_load=[
        ServerState.check_server,
        AlbumState.load_from_route(AuthState.access_token),
    ],
)
app.add_page(
    person_detail,
    PERSON_DETAIL_ROUTE,
    on_load=[
        ServerState.check_server,
        PersonState.load_from_route(AuthState.access_token),
    ],
)
app.add_page(
    file_detail,
    FILE_DETAIL_ROUTE,
    on_load=[
        ServerState.check_server,
        FileState.load_from_route(AuthState.access_token),
    ],
)
app.add_page(
    label_detail,
    LABEL_DETAIL_ROUTE,
    on_load=[
        ServerState.check_server,
        LabelState.load_from_route(AuthState.access_token),
    ],
)
app.add_page(
    track_edit,
    TRACK_EDIT_ROUTE,
    on_load=[
        ServerState.check_server,
        TrackState.load_from_route(AuthState.access_token),
    ],
)
app.add_page(
    album_edit,
    ALBUM_EDIT_ROUTE,
    on_load=[
        ServerState.check_server,
        AlbumState.load_from_route(AuthState.access_token),
    ],
)
app.add_page(
    person_edit,
    PERSON_EDIT_ROUTE,
    on_load=[
        ServerState.check_server,
        PersonState.load_from_route(AuthState.access_token),
    ],
)
app.add_page(
    file_edit,
    FILE_EDIT_ROUTE,
    on_load=[
        ServerState.check_server,
        FileState.load_from_route(AuthState.access_token),
    ],
)
app.add_page(
    label_edit,
    LABEL_EDIT_ROUTE,
    on_load=[
        ServerState.check_server,
        LabelState.load_from_route(AuthState.access_token),
    ],
)
