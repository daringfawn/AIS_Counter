# AIS Counter API

Every route this server answers, apart from the pages at /login/*, /join/*, /i/{scope} and /docs/*. Generated from the code by scripts/api_docs.sh: an app's own routes get their docs the same way, and a test fails until they do.

This file is generated: do not edit it. Change the docs next to the handlers and run `scripts/api_docs.sh`.

## Contents

- [Calling the API](#calling-the-api)
- [Errors](#errors)
- [Account](#account)
- [Sign-in](#sign-in)
- [API keys](#api-keys)
- [Admin](#admin)
- [Invite links](#invite-links)
- [Owner](#owner)
- [Monitoring](#monitoring)
- [AIS](#ais)
- [About](#about)
- [Instances](#instances)
- [Schemas](#schemas)

## Calling the API

| Way in | How |
|---|---|
| Browser session | A browser session. Its POSTs carry csrf_token in the body. The cookie's name is server.cookie_name, with the __Host- prefix while server.secure_cookies is on. |
| API key | An API key, as Authorization: Bearer <id>.<secret>. |

## Errors

An error reply is a JSON object whose `error` says what went wrong.

| Status | Meaning | Body |
|---|---|---|
| 400 | The request was refused as it stands. | [`Error`](#error) |
| 401 | Not signed in. | [`Error`](#error) |
| 403 | Not allowed, or a bad csrf_token. | [`Error`](#error) |
| 404 | No such thing, or this feature is switched off. | [`Error`](#error) |
| 409 | The record has moved on: an undo too late, or a stale edit. | [`Error`](#error) |
| 410 | Gone for good: an instance that was deleted. | [`Error`](#error) |
| 413 | Over a size or storage limit. | [`Error`](#error) |
| 429 | Too many requests. | [`Error`](#error) |
| 503 | In maintenance mode, or the instance is being restored. Retry-After says when to try again. | [`Maintenance`](#maintenance) |

## Account

| Method | Path | Summary | Who may call |
|---|---|---|---|
| POST | [`/api/account/login-link`](#post-apiaccountlogin-link) | A login link for yourself | browser session or API key, anyone signed in |
| POST | [`/api/account/login-link/cancel`](#post-apiaccountlogin-linkcancel) | Stop your own login link working | browser session or API key, anyone signed in |
| POST | [`/api/account/matlab`](#post-apiaccountmatlab) | Set where MATLAB is on your computer | browser session only, anyone signed in |
| POST | [`/api/account/password`](#post-apiaccountpassword) | Set or clear your password | browser session only, anyone signed in |
| POST | [`/api/account/pin`](#post-apiaccountpin) | Set or clear your PIN | browser session only, anyone signed in |
| POST | [`/api/account/rename`](#post-apiaccountrename) | Rename your account | browser session or API key, anyone signed in |
| GET | [`/api/account/sessions`](#get-apiaccountsessions) | Your signed-in devices | browser session or API key, anyone signed in |
| POST | [`/api/account/sessions/revoke-others`](#post-apiaccountsessionsrevoke-others) | Sign out every other device | browser session or API key, anyone signed in |
| POST | [`/api/account/sessions/{session_id}/label`](#post-apiaccountsessionssession_idlabel) | Name one of your devices | browser session or API key, anyone signed in |
| POST | [`/api/account/sessions/{session_id}/revoke`](#post-apiaccountsessionssession_idrevoke) | Sign out one of your devices | browser session or API key, anyone signed in |
| POST | [`/api/account/shortcuts`](#post-apiaccountshortcuts) | Save your rebound keyboard shortcuts | browser session or API key, anyone signed in |
| POST | [`/api/account/theme`](#post-apiaccounttheme) | Pick your theme | browser session or API key, anyone signed in |
| POST | [`/api/account/themes`](#post-apiaccountthemes) | Replace your own themes | browser session or API key, anyone signed in |
| POST | [`/api/account/two-factor/confirm`](#post-apiaccounttwo-factorconfirm) | Turn two-factor on | browser session only, anyone signed in |
| POST | [`/api/account/two-factor/disable`](#post-apiaccounttwo-factordisable) | Turn two-factor off | browser session only, anyone signed in |
| POST | [`/api/account/two-factor/start`](#post-apiaccounttwo-factorstart) | Begin two-factor setup | browser session only, anyone signed in |
| GET | [`/api/account/view-links`](#get-apiaccountview-links) | Your view links | browser session only, anyone signed in |
| POST | [`/api/account/view-links`](#post-apiaccountview-links) | Make a view link to your account | browser session only, anyone signed in |
| POST | [`/api/account/view-links/{link_id}/revoke`](#post-apiaccountview-linkslink_idrevoke) | Stop one of your view links | browser session only, anyone signed in |
| POST | [`/api/bulk/account/sessions/revoke`](#post-apibulkaccountsessionsrevoke) | Sign out one of your devices, for many at once | browser session or API key, anyone signed in |
| GET | [`/api/changes`](#get-apichanges) | Hear when what a page shows has changed | browser session only, anyone signed in |
| GET | [`/api/language`](#get-apilanguage) | The UI's text | anyone |
| POST | [`/api/logout`](#post-apilogout) | Sign out | browser session or API key, anyone signed in |
| POST | [`/api/logs/events`](#post-apilogsevents) | Record what happened on the page | browser session or API key, anyone signed in |
| GET | [`/api/me`](#get-apime) | Who am I | browser session or API key, anyone signed in |
| GET | [`/api/team`](#get-apiteam) | List team | browser session or API key, anyone signed in |

### POST /api/account/login-link

A login link for yourself

A link that signs your own account in on a browser or another device. An API key may ask only if your account let it, from a browser session (POST /api/keys/{key_id}/sign-in); its link works once, for at most 15 minutes.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`create_my_login_link`](mcp.md#create_my_login_link) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `expires_in_minutes` | integer or null | no | 0 to 525600 | 0 never expires. Default auth.login_token_ttl_seconds for a link that works once, auth.multi_use_login_token_ttl_seconds otherwise. |
| `max_uses` | integer or null | no | 0 to 1000 | Sign-ins the link allows: 1-1000, or 0 for unlimited. Default 1. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `expires_at` | string (date-time) or null | yes |  | null when it never expires. |
| `expires_in_seconds` | integer | yes |  | 0 when it never expires. |
| `login_path` | string | yes |  | Path of the login link. A credential: treat it like a password. |
| `login_url` | string | no |  | The same link as a full address, on server.public_url (or a guess from the listen address). A credential: treat it like a password. Empty from the portal-only owner link. |
| `max_uses` | integer | yes |  | 0 when unlimited. |
| `unlimited` | boolean | yes |  |  |

### POST /api/account/login-link/cancel

Stop your own login link working

Void your account's live login link without making a new one. Devices it already signed in stay signed in. Answers with removed: 0 or 1.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`cancel_my_login_link`](mcp.md#cancel_my_login_link) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |
| `removed` | integer | yes |  | Links removed: 0 or 1. |

### POST /api/account/matlab

Set where MATLAB is on your computer

Body: {path}: where MATLAB is on the caller's own computer, written into their replay zips (app/analysis/matlab_bundle.py). Empty clears it. A session only: this value decides what those scripts execute.

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `path` | string | yes |  | Where MATLAB is on your computer. Empty clears it. No double quotes. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |
| `path` | string | yes |  | As saved, trimmed. |

### POST /api/account/password

Set or clear your password

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `code` | string | no |  |  |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `password_digest` | string | yes |  |  |
| `username` | string | yes |  |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `has_password` | boolean | yes |  |  |
| `ok` | boolean | yes |  |  |

### POST /api/account/pin

Set or clear your PIN

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 400, 401, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `pin` | string | yes |  |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `has_pin` | boolean | yes |  |  |
| `ok` | boolean | yes |  |  |

### POST /api/account/rename

Rename your account

Change your own display name (1-80 characters). expect, when given, is the name you think it has now; if someone changed it meanwhile the rename is refused with the current name, so nothing is overwritten unseen.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`rename_account`](mcp.md#rename_account) |
| Errors | 400, 401, 403, 409, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `display_name` | string | yes | 1 to 80 characters |  |
| `expect` | string or null | no |  |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `display_name` | string | yes |  |  |
| `ok` | boolean | yes |  |  |

### GET /api/account/sessions

Your signed-in devices

Where your account is signed in, a page at a time: id, when it started and was last seen, the browser, and the name you gave it. Through an API key no device is current. next is the offset of the following page, or null on the last one.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`list_my_sessions`](mcp.md#list_my_sessions) |
| Errors | 400, 401, 403, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `limit` | query | integer | no | 1 to 1000; default `200` | Rows to return. Default 200. |
| `offset` | query | integer | no | at least 0 | Rows to skip: the next value of the previous page. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `next` | integer or null | yes |  | Offset of the next page, or null on the last one. |
| `sessions` | array of [`Session`](#session) | yes |  |  |
| `total` | integer | yes |  |  |

### POST /api/account/sessions/revoke-others

Sign out every other device

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`revoke_my_other_sessions`](mcp.md#revoke_my_other_sessions) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |
| `removed` | integer | yes |  |  |

### POST /api/account/sessions/{session_id}/label

Name one of your devices

Give one of your devices a name (at most 80 characters; empty clears it). expect, when given, is the name you think it has now.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`label_my_session`](mcp.md#label_my_session) |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `session_id` | path | string | yes |  | The device's id, from GET /api/account/sessions or GET /api/admin/users/{user_id}/sessions (list_my_sessions or admin_list_user_sessions over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `expect` | string or null | no |  | The name you think it has. Answers 409 if it has another. |
| `label` | string | yes | at most 80 characters | At most 80 characters. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `label` | string | yes |  |  |
| `ok` | boolean | yes |  |  |

### POST /api/account/sessions/{session_id}/revoke

Sign out one of your devices

End one of your signed-in sessions; that browser has to sign in again.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`revoke_my_session`](mcp.md#revoke_my_session) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `session_id` | path | string | yes |  | The device's id, from GET /api/account/sessions or GET /api/admin/users/{user_id}/sessions (list_my_sessions or admin_list_user_sessions over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/account/shortcuts

Save your rebound keyboard shortcuts

Replace the caller's rebound keyboard shortcuts with the map sent (static/js/shortcuts.js sends the whole map on every change).

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`set_shortcuts`](mcp.md#set_shortcuts) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `shortcuts` | map of array of string | yes |  | Action id to the keys bound to it. Replaces the whole map; {} puts every key back to its default. Action ids the screens do not know are ignored. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/account/theme

Pick your theme

Switch to another theme from your list (or the defaults), by its id.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`set_theme`](mcp.md#set_theme) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `theme_id` | string | yes |  | A theme's id. Empty for the first in the list. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |
| `theme_id` | string | yes |  |  |

### POST /api/account/themes

Replace your own themes

Replace your whole list of color themes (1 to 40) and pick the one you use. themes: null goes back to following the app's defaults. A theme is the Theme schema in the API reference (config/api.json): id, name, mode light|dark, accent, second, and optional colors as #rrggbb.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`set_themes`](mcp.md#set_themes) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `builtins` | integer | no |  | Which built-in themes this list has seen: the highest since in Theme.builtIn (static/js/theme.js) when it was saved. Built-in themes added after that join the list the browser shows. Left out: 0, the first ones. |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `theme_id` | string | no |  | The theme you use. |
| `themes` | array of [`Theme`](#theme) or null | no |  | Your whole list, 1 to 40 themes. null goes back to following the app's defaults. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |
| `theme_id` | string | yes |  |  |
| `themes` | array of [`Theme`](#theme) or null | yes |  | What you now see; null while the built-in themes apply. |
| `themes_builtins` | integer | yes |  | Which built-in themes that list has seen (see builtins on POST /api/account/themes). |
| `themes_custom` | boolean | yes |  |  |

### POST /api/account/two-factor/confirm

Turn two-factor on

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `code` | string | yes |  |  |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `recovery_codes` | array of string | yes |  |  |

### POST /api/account/two-factor/disable

Turn two-factor off

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `code` | string | yes |  |  |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/account/two-factor/start

Begin two-factor setup

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `secret` | string | yes |  |  |

### GET /api/account/view-links

Your view links

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 401, 403, 429, 503 |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `links` | array of [`ViewLink`](#viewlink) | yes |  | Newest first, revoked and expired ones included for 30 days. |

### POST /api/account/view-links

Make a view link to your account

A link that shows your account to whoever opens it, read-only, with no sign-in. It lasts 7 days and any number of visits unless you say otherwise. The path is shown only now.

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `auto_open` | boolean | no |  | Open the view as soon as the link is visited, without the visitor pressing Open view. Needs max_uses 0 (unlimited). Default false. |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `expires_in_minutes` | integer or null | no | 0 to 525600 | 0 never expires. Default 10080 (7 days). |
| `label` | string | no | at most 80 characters | What the link is for, shown in the list of links. At most 80 characters. |
| `max_uses` | integer or null | no | 0 to 1000 | Visits the link allows: 1-1000, or 0 (the default) for unlimited. |
| `show_banner` | boolean | no |  | Show the visitor a banner saying whose account this is, read-only, with a Stop viewing button. Default false: the view is read-only either way, with nothing saying so. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `link` | [`ViewLink`](#viewlink) | yes |  |  |
| `view_path` | string | yes |  | Path of the view link. Anyone holding it sees the account read-only: treat it like a password. Shown only now. |

### POST /api/account/view-links/{link_id}/revoke

Stop one of your view links

The link stops working, and every view it has open ends.

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `link_id` | path | string | yes | 1 to 64 characters | The link's id, from the list of the account's view links. |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ended` | integer | yes |  | Views it had open, now ended. |
| `link` | [`ViewLink`](#viewlink) | yes |  |  |

### POST /api/bulk/account/sessions/revoke

Sign out one of your devices, for many at once

Runs POST /api/account/sessions/{session_id}/revoke once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`revoke_my_session_bulk`](mcp.md#revoke_my_session_bulk) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].session_id` | string | yes |  | The device's id, from GET /api/account/sessions or GET /api/admin/users/{user_id}/sessions (list_my_sessions or admin_list_user_sessions over MCP). |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

### GET /api/changes

Hear when what a page shows has changed

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 400, 401, 403, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `topics` | query | string | no |  | The topics this page watches, comma-separated: lower-case words like jobs or files, at most 32. |

**Reply 200**: Success

Text, as `text/event-stream`.

### GET /api/language

The UI's text

|  |  |
|---|---|
| Who may call | anyone |
| Errors | 429, 503 |

**Reply 200**: Success

An empty object.

### POST /api/logout

Sign out

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: Ends a browser session; a key has none to end. |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/logs/events

Record what happened on the page

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: The browser's own activity reports (track.js), not an action. |
| Errors | 400, 401, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `events` | array of object | yes |  |  |
| `tab` | string | yes |  |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `accepted` | integer | yes |  |  |

### GET /api/me

Who am I

The account this API key belongs to, the role it acts with (role -- never higher than the key's own scope), and the account's own role.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`whoami`](mcp.md#whoami) |
| Errors | 401, 429, 503 |

**Reply 200**: Success

[`Me`](#me).

### GET /api/team

List team

People with an active account, a page at a time: id and display name.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`list_team`](mcp.md#list_team) |
| Errors | 400, 401, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `limit` | query | integer | no | 1 to 1000; default `200` | Rows to return. Default 200. |
| `offset` | query | integer | no | at least 0 | Rows to skip: the next value of the previous page. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `members` | array of [`Member`](#member) | yes |  |  |
| `next` | integer or null | yes |  | Offset of the next page, or null on the last one. |
| `total` | integer | yes |  |  |

## Sign-in

| Method | Path | Summary | Who may call |
|---|---|---|---|
| POST | [`/api/login`](#post-apilogin) | Redeem a login link | anyone |
| GET | [`/api/login/options`](#get-apiloginoptions) | What sign-in offers | anyone |
| POST | [`/api/login/password`](#post-apiloginpassword) | Sign in with a password | anyone |
| POST | [`/api/login/two-factor`](#post-apilogintwo-factor) | Finish a sign-in with a code | anyone |
| POST | [`/api/view`](#post-apiview) | Open a view link | anyone |

### POST /api/login

Redeem a login link

|  |  |
|---|---|
| Who may call | anyone |
| Errors | 400, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `credential` | string | yes |  |  |

**Reply 200**: Success

[`SignIn`](#signin).

### GET /api/login/options

What sign-in offers

|  |  |
|---|---|
| Who may call | anyone |
| Errors | 429, 503 |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `passwords` | boolean | yes |  |  |
| `salt` | string | no |  |  |
| `two_factor` | boolean | yes |  |  |

### POST /api/login/password

Sign in with a password

|  |  |
|---|---|
| Who may call | anyone |
| Errors | 400, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `password_digest` | string | yes |  |  |
| `username` | string | yes |  |  |

**Reply 200**: Success

[`SignIn`](#signin).

### POST /api/login/two-factor

Finish a sign-in with a code

|  |  |
|---|---|
| Who may call | anyone |
| Errors | 400, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `challenge` | string | yes |  |  |
| `code` | string | yes |  |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/view

Open a view link

Opens the account a view link shows, read-only, in this browser. Any session the browser held ends first. A view never asks for a two-factor code: it can change nothing. With auto, a link made without auto_open answers 409 and spends nothing.

|  |  |
|---|---|
| Who may call | anyone |
| Errors | 400, 403, 409, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `auto` | boolean | no |  |  |
| `credential` | string | yes |  |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

## API keys

| Method | Path | Summary | Who may call |
|---|---|---|---|
| GET | [`/api/admin/keys`](#get-apiadminkeys) | Every key in the app | browser session only, admins |
| POST | [`/api/admin/keys`](#post-apiadminkeys) | Create a key that acts as someone else | browser session only, admins |
| POST | [`/api/admin/keys/{key_id}/delete`](#post-apiadminkeyskey_iddelete) | Delete anyone's key | browser session only, admins |
| POST | [`/api/admin/keys/{key_id}/expiry`](#post-apiadminkeyskey_idexpiry) | Change when anyone's key expires | browser session only, admins |
| POST | [`/api/admin/keys/{key_id}/rename`](#post-apiadminkeyskey_idrename) | Rename anyone's key | browser session only, admins |
| POST | [`/api/admin/keys/{key_id}/restore`](#post-apiadminkeyskey_idrestore) | Undo deleting anyone's key | browser session only, admins |
| POST | [`/api/admin/keys/{key_id}/revoke`](#post-apiadminkeyskey_idrevoke) | Revoke anyone's key | browser session or API key, admins |
| GET | [`/api/admin/users/{user_id}/keys`](#get-apiadminusersuser_idkeys) | An account's keys | browser session or API key, admins |
| POST | [`/api/admin/users/{user_id}/keys`](#post-apiadminusersuser_idkeys) | Make a key for an account | browser session or API key, admins |
| GET | [`/api/keys`](#get-apikeys) | Your API keys | browser session only, anyone signed in |
| POST | [`/api/keys`](#post-apikeys) | Create an API key | browser session only, anyone signed in |
| POST | [`/api/keys/self/mint`](#post-apikeysselfmint) | Make a short-lived key for an agent | API key only, anyone signed in |
| POST | [`/api/keys/self/revoke`](#post-apikeysselfrevoke) | Revoke the calling key | API key only, anyone signed in |
| POST | [`/api/keys/self/rotate`](#post-apikeysselfrotate) | Rotate the calling key | API key only, anyone signed in |
| POST | [`/api/keys/{key_id}/delete`](#post-apikeyskey_iddelete) | Delete one of your keys | browser session only, anyone signed in |
| POST | [`/api/keys/{key_id}/expiry`](#post-apikeyskey_idexpiry) | Change when one of your keys expires | browser session only, anyone signed in |
| POST | [`/api/keys/{key_id}/mint-keys`](#post-apikeyskey_idmint-keys) | Let one of your keys make keys | browser session only, anyone signed in |
| POST | [`/api/keys/{key_id}/rename`](#post-apikeyskey_idrename) | Rename one of your keys | browser session only, anyone signed in |
| POST | [`/api/keys/{key_id}/restore`](#post-apikeyskey_idrestore) | Undo deleting one of your keys | browser session only, anyone signed in |
| POST | [`/api/keys/{key_id}/revoke`](#post-apikeyskey_idrevoke) | Revoke one of your keys | browser session only, anyone signed in |
| POST | [`/api/keys/{key_id}/rotate`](#post-apikeyskey_idrotate) | Rotate one of your keys | browser session only, anyone signed in |
| POST | [`/api/keys/{key_id}/sign-in`](#post-apikeyskey_idsign-in) | Let one of your keys make sign-in links | browser session only, anyone signed in |

### GET /api/admin/keys

Every key in the app

|  |  |
|---|---|
| Who may call | browser session only, admins |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `limit` | query | integer | no | 1 to 1000; default `200` | Rows to return. Default 200. |
| `offset` | query | integer | no | at least 0 | Rows to skip: the next value of the previous page. |
| `q` | query | string | no |  | Keep keys whose name or owner contains this, in any case. |
| `live` | query | string | no | one of `true` | Leave out revoked and expired keys. |
| `sort` | query | string | no | one of `display_name`, `name`, `role`, `last_used_at`, `expires_at`, `created_at` | Field to sort the whole list by. Rows without it go last. |
| `dir` | query | string | no | one of `asc`, `desc` | Default asc. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `keys` | array of [`APIKey`](#apikey) | yes |  |  |
| `next` | integer or null | yes |  | Offset of the next page, or null on the last one. |
| `total` | integer | yes |  |  |

### POST /api/admin/keys

Create a key that acts as someone else

Any admin may do this for an ordinary user, and only the owner for another admin. Nobody may do it for the owner. The key records who made it and shows that to the person it acts as.

|  |  |
|---|---|
| Who may call | browser session only, admins |
| Errors | 400, 401, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `expires_in_days` | integer or null | no | 0 to 3650 | Absent or null: the configured default. 0: never expires. |
| `name` | string | yes | 1 to 80 characters |  |
| `role` | string | no | one of `admin`, `user`, `viewer`; default `user` |  |
| `user_id` | integer | yes | at least 1 |  |

**Reply 201**: Success

[`NewAPIKey`](#newapikey).

### POST /api/admin/keys/{key_id}/delete

Delete anyone's key

|  |  |
|---|---|
| Who may call | browser session only, admins |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `key_id` | path | string | yes |  | The key's id, from GET /api/keys (GET /api/admin/keys for anyone's). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/admin/keys/{key_id}/expiry

Change when anyone's key expires

|  |  |
|---|---|
| Who may call | browser session only, admins |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `key_id` | path | string | yes |  | The key's id, from GET /api/keys (GET /api/admin/keys for anyone's). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `expires_in_days` | integer | yes | 0 to 3650 | Counted from now. 0 means it never expires. |

**Reply 200**: Success

[`APIKey`](#apikey).

### POST /api/admin/keys/{key_id}/rename

Rename anyone's key

|  |  |
|---|---|
| Who may call | browser session only, admins |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `key_id` | path | string | yes |  | The key's id, from GET /api/keys (GET /api/admin/keys for anyone's). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `expect` | string or null | no |  | The name you think it has. Answers 409 if it has another. |
| `name` | string | yes | 1 to 80 characters | 1-80 characters. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `name` | string | yes |  |  |
| `ok` | boolean | yes |  |  |

### POST /api/admin/keys/{key_id}/restore

Undo deleting anyone's key

|  |  |
|---|---|
| Who may call | browser session only, admins |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `key_id` | path | string | yes |  | The key's id, from GET /api/keys (GET /api/admin/keys for anyone's). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

[`APIKey`](#apikey).

### POST /api/admin/keys/{key_id}/revoke

Revoke anyone's key

Stops the key at once, and every key it made, down the chain. Needs a browser session or a key with may_mint_keys (any other key gets 403 key_minting_off), which may not revoke the owner's keys.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | None, HTTP only: Manages API keys, which no MCP tool does. |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `key_id` | path | string | yes |  | The key's id, from GET /api/keys (GET /api/admin/keys for anyone's). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### GET /api/admin/users/{user_id}/keys

An account's keys

One account's keys, revoked and expired ones included, newest first. Each row says which key minted it (minted_by_key, empty when a person made it). Needs a browser session or a key with may_mint_keys; any other key gets 403 key_minting_off. Follows the owner ladder: nobody lists the owner's keys this way, and only the owner lists another admin's.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | None, HTTP only: Manages API keys, which no MCP tool does. |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `user_id` | path | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `keys` | array of [`APIKey`](#apikey) | yes |  |  |

### POST /api/admin/users/{user_id}/keys

Make a key for an account

Needs a browser session or a key the owner allowed to make keys (may_mint_keys); any other key gets 403 key_minting_off. The role is capped at the account's own; expires_in_days is required (1-365). Never for the owner. The new key records the key that made it, can never make keys or sign-in links itself, and is revoked when that key is revoked or deleted. Answers with the key and its credential, shown only now.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | None, HTTP only: Makes an API key, which no MCP tool does. |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `user_id` | path | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `expires_in_days` | integer | yes | 1 to 365 | Required: 1-365. A minted key always expires. |
| `name` | string | yes | 1 to 80 characters |  |
| `role` | string | yes | one of `admin`, `user`, `viewer` | Capped at the account's own role. |

**Reply 201**: Success

[`NewAPIKey`](#newapikey).

### GET /api/keys

Your API keys

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `limit` | query | integer | no | 1 to 1000; default `200` | Rows to return. Default 200. |
| `offset` | query | integer | no | at least 0 | Rows to skip: the next value of the previous page. |
| `q` | query | string | no |  | Keep keys whose name contains this, in any case. |
| `live` | query | string | no | one of `true` | Leave out revoked and expired keys. |
| `sort` | query | string | no | one of `name`, `role`, `last_used_at`, `expires_at`, `created_at` | Field to sort the whole list by. Rows without it go last. |
| `dir` | query | string | no | one of `asc`, `desc` | Default asc. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `keys` | array of [`APIKey`](#apikey) | yes |  |  |
| `next` | integer or null | yes |  | Offset of the next page, or null on the last one. |
| `total` | integer | yes |  |  |

### POST /api/keys

Create an API key

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 400, 401, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `expires_in_days` | integer or null | no | 0 to 3650 | Absent or null: the configured default. 0: never expires. |
| `name` | string | yes | 1 to 80 characters |  |
| `role` | string | no | one of `admin`, `user`, `viewer`; default `user` |  |

**Reply 201**: Success

[`NewAPIKey`](#newapikey).

### POST /api/keys/self/mint

Make a short-lived key for an agent

Makes an agent key: acts as the same account as the calling key, an hour by default (expires_in_minutes, 1-1440, never past the calling key's expiry), with the calling key's role or a lower one. Use it to call this HTTP API directly, with Authorization: Bearer <credential>, for bulk work, large data or a route that has no MCP tool. It is revoked with the calling key, cannot make agent keys itself, and a key holds at most 5 live ones. Answers the key and its credential (shown only now), the server's base_url, the API reference's address and the address that revokes it.

|  |  |
|---|---|
| Who may call | API key only, anyone signed in |
| MCP tool | [`mint_api_key`](mcp.md#mint_api_key) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `expires_in_minutes` | integer or null | no | 1 to 1440 | 1-1440 (24 hours). Default 60. Never later than the calling key's own expiry. |
| `name` | string | no | at most 80 characters | A label for the key list. Default: Agent key. |
| `role` | string | no | one of `admin`, `user`, `viewer` | Default: the calling key's role. May be lower, never higher. |

**Reply 201**: Success

[`AgentKey`](#agentkey).

### POST /api/keys/self/revoke

Revoke the calling key

Revokes the calling key at once, with the keys, login links and invite links it made. A viewer key may call it.

|  |  |
|---|---|
| Who may call | API key only, anyone signed in |
| MCP tool | None, HTTP only: Revokes the calling key: over MCP it would end the connection's own key. |
| Errors | 400, 401, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/keys/self/rotate

Rotate the calling key

Gives the calling key a new secret and answers its new credential, shown only now. The old secret stops working at once. The key's id, name, role, grants, lineage and expiry stay as they are, so the keys and links it made keep working; rotating never extends the expiry. A viewer key may call it.

|  |  |
|---|---|
| Who may call | API key only, anyone signed in |
| MCP tool | None, HTTP only: Makes an API key's credential, which no MCP tool does. |
| Errors | 400, 401, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

[`RotatedKey`](#rotatedkey).

### POST /api/keys/{key_id}/delete

Delete one of your keys

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `key_id` | path | string | yes |  | The key's id, from GET /api/keys (GET /api/admin/keys for anyone's). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/keys/{key_id}/expiry

Change when one of your keys expires

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `key_id` | path | string | yes |  | The key's id, from GET /api/keys (GET /api/admin/keys for anyone's). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `expires_in_days` | integer | yes | 0 to 3650 | Counted from now. 0 means it never expires. |

**Reply 200**: Success

[`APIKey`](#apikey).

### POST /api/keys/{key_id}/mint-keys

Let one of your keys make keys

The owner or an instance admin, on one of your own admin-role keys. When on, the key may make keys for other accounts (never the owner's) through POST /api/admin/users/{user_id}/keys, list them, and revoke them. Each key it makes records it, and revoking or deleting this key revokes them all.

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `key_id` | path | string | yes |  | The key's id, from GET /api/keys (GET /api/admin/keys for anyone's). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `may_mint_keys` | boolean | yes |  | true lets this key make, list and revoke other accounts' keys, each recording this key and revoked with it. |

**Reply 200**: Success

[`APIKey`](#apikey).

### POST /api/keys/{key_id}/rename

Rename one of your keys

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `key_id` | path | string | yes |  | The key's id, from GET /api/keys (GET /api/admin/keys for anyone's). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `expect` | string or null | no |  | The name you think it has. Answers 409 if it has another. |
| `name` | string | yes | 1 to 80 characters | 1-80 characters. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `name` | string | yes |  |  |
| `ok` | boolean | yes |  |  |

### POST /api/keys/{key_id}/restore

Undo deleting one of your keys

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `key_id` | path | string | yes |  | The key's id, from GET /api/keys (GET /api/admin/keys for anyone's). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

[`APIKey`](#apikey).

### POST /api/keys/{key_id}/revoke

Revoke one of your keys

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `key_id` | path | string | yes |  | The key's id, from GET /api/keys (GET /api/admin/keys for anyone's). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/keys/{key_id}/rotate

Rotate one of your keys

The owner only: gives one of the owner's own keys a new secret and answers its new credential, shown only now. The old secret stops working at once; nothing else about the key changes.

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `key_id` | path | string | yes |  | The key's id, from GET /api/keys (GET /api/admin/keys for anyone's). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

[`RotatedKey`](#rotatedkey).

### POST /api/keys/{key_id}/sign-in

Let one of your keys make sign-in links

Off by default. When on, the key may ask POST /api/account/login-link for a link that signs your account in on a browser, which then can do everything you can, including what keys may not. The link works once, for at most 15 minutes.

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `key_id` | path | string | yes |  | The key's id, from GET /api/keys (GET /api/admin/keys for anyone's). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `may_sign_in` | boolean | yes |  | true lets the key make a login link for your account: one that works once, for at most 15 minutes. |

**Reply 200**: Success

[`APIKey`](#apikey).

## Admin

| Method | Path | Summary | Who may call |
|---|---|---|---|
| GET | [`/api/admin/mirrors`](#get-apiadminmirrors) | Mirrors between accounts | browser session or API key, admins |
| POST | [`/api/admin/mirrors`](#post-apiadminmirrors) | Mirror one account's data into another | browser session or API key, admins |
| POST | [`/api/admin/mirrors/{mirror_id}/delete`](#post-apiadminmirrorsmirror_iddelete) | End a mirror | browser session or API key, admins |
| POST | [`/api/admin/mirrors/{mirror_id}/sync`](#post-apiadminmirrorsmirror_idsync) | Bring a mirror up to date now | browser session or API key, admins |
| GET | [`/api/admin/theme-defaults`](#get-apiadmintheme-defaults) | Default themes | browser session or API key, admins |
| POST | [`/api/admin/theme-defaults`](#post-apiadmintheme-defaults) | Replace the default themes | browser session or API key, admins |
| GET | [`/api/admin/users`](#get-apiadminusers) | List users | browser session or API key, admins |
| POST | [`/api/admin/users`](#post-apiadminusers) | Create an account | browser session or API key, admins |
| POST | [`/api/admin/users/{user_id}/cancel-login-link`](#post-apiadminusersuser_idcancel-login-link) | Stop an account's login link working | browser session or API key, admins |
| POST | [`/api/admin/users/{user_id}/copy-from`](#post-apiadminusersuser_idcopy-from) | Copy another account's data into this one | browser session or API key, admins |
| POST | [`/api/admin/users/{user_id}/delete`](#post-apiadminusersuser_iddelete) | Delete an account | browser session or API key, admins |
| POST | [`/api/admin/users/{user_id}/disabled`](#post-apiadminusersuser_iddisabled) | Disable or enable a user | browser session or API key, admins |
| POST | [`/api/admin/users/{user_id}/expiry`](#post-apiadminusersuser_idexpiry) | Set when an account expires | browser session or API key, admins |
| POST | [`/api/admin/users/{user_id}/reissue-login`](#post-apiadminusersuser_idreissue-login) | A new login link for an account | browser session or API key, admins |
| POST | [`/api/admin/users/{user_id}/rename`](#post-apiadminusersuser_idrename) | Rename someone | browser session or API key, admins |
| POST | [`/api/admin/users/{user_id}/reset-two-factor`](#post-apiadminusersuser_idreset-two-factor) | Turn off an account's two-factor | browser session or API key, admins |
| POST | [`/api/admin/users/{user_id}/revoke-access`](#post-apiadminusersuser_idrevoke-access) | Revoke a user's access | browser session or API key, admins |
| POST | [`/api/admin/users/{user_id}/role`](#post-apiadminusersuser_idrole) | Change an account's role | browser session or API key, admins |
| GET | [`/api/admin/users/{user_id}/sessions`](#get-apiadminusersuser_idsessions) | An account's signed-in devices | browser session or API key, admins |
| POST | [`/api/admin/users/{user_id}/sessions/{session_id}/revoke`](#post-apiadminusersuser_idsessionssession_idrevoke) | Sign out one of an account's devices | browser session or API key, admins |
| POST | [`/api/admin/users/{user_id}/theme`](#post-apiadminusersuser_idtheme) | Give an account a theme | browser session or API key, admins |
| GET | [`/api/admin/users/{user_id}/view-links`](#get-apiadminusersuser_idview-links) | An account's view links | browser session or API key, admins |
| POST | [`/api/admin/users/{user_id}/view-links`](#post-apiadminusersuser_idview-links) | Make a view link to an account | browser session or API key, admins |
| POST | [`/api/admin/users/{user_id}/view-links/{link_id}/revoke`](#post-apiadminusersuser_idview-linkslink_idrevoke) | Stop an account's view link | browser session or API key, admins |
| POST | [`/api/bulk/admin/users/cancel-login-link`](#post-apibulkadminuserscancel-login-link) | Stop an account's login link working, for many at once | browser session or API key, admins |
| POST | [`/api/bulk/admin/users/delete`](#post-apibulkadminusersdelete) | Delete an account, for many at once | browser session or API key, admins |
| POST | [`/api/bulk/admin/users/disabled`](#post-apibulkadminusersdisabled) | Disable or enable a user, for many at once | browser session or API key, admins |
| POST | [`/api/bulk/admin/users/reset-two-factor`](#post-apibulkadminusersreset-two-factor) | Turn off an account's two-factor, for many at once | browser session or API key, admins |
| POST | [`/api/bulk/admin/users/revoke-access`](#post-apibulkadminusersrevoke-access) | Revoke a user's access, for many at once | browser session or API key, admins |
| POST | [`/api/bulk/admin/users/role`](#post-apibulkadminusersrole) | Change an account's role, for many at once | browser session or API key, admins |
| POST | [`/api/bulk/admin/users/sessions/revoke`](#post-apibulkadminuserssessionsrevoke) | Sign out one of an account's devices, for many at once | browser session or API key, admins |

### GET /api/admin/mirrors

Mirrors between accounts

Every mirror, or with user_id only those that account is on, with each one's last sync, its report and any error.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_list_mirrors`](mcp.md#admin_list_mirrors) |
| Errors | 400, 401, 403, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `user_id` | query | integer | no | at least 0 | Only the mirrors this account is on, either side. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `mirrors` | array of [`Mirror`](#mirror) | yes |  |  |

### POST /api/admin/mirrors

Mirror one account's data into another

Copies what from_user_id makes in the app to to_user_id, and keeps the copies current: new records, changes and deletes follow within about a minute. two_way mirrors to_user_id's back as well; when a record changed on both sides, the later change wins. Records that arrived through a mirror are never mirrored onward. The parts are copy-from's (themes and shortcuts are not mirrored); the refusals are copy-from's, plus 409 when the two accounts already have a mirror. The first sync runs now, and the reply carries its report.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_create_mirror`](mcp.md#admin_create_mirror) |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `from_user_id` | integer | yes | at least 1 | The account whose data is mirrored. |
| `on_name_clash` | string | no | one of `suffix`, `merge`, `skip` | A record whose name the other account already has: suffix (the default) copies it with " (from <name>)" added; skip leaves it out. merge is suffix here. |
| `to_user_id` | integer | yes | at least 1 | The account that receives the copies. |
| `two_way` | boolean | no |  | Mirror to_user_id's data back to from_user_id too. When a record changed on both sides, the later change wins. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `mirror` | [`Mirror`](#mirror) or null | yes |  |  |

### POST /api/admin/mirrors/{mirror_id}/delete

End a mirror

The mirror stops. Its copies stay, as ordinary records of the account they are in, unless remove_copies is true.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_delete_mirror`](mcp.md#admin_delete_mirror) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `mirror_id` | path | integer | yes | at least 1 | The mirror's id, from GET /api/admin/mirrors (admin_list_mirrors over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `remove_copies` | boolean | no |  | Delete the copies the mirror made too. Without it they stay, as ordinary records of the account they are in. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |
| `removed` | integer | yes |  | Copies deleted (remove_copies). |

### POST /api/admin/mirrors/{mirror_id}/sync

Bring a mirror up to date now

Runs the mirror's sync now and answers with it; the sync also runs on its own every 30 seconds or so.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_sync_mirror`](mcp.md#admin_sync_mirror) |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `mirror_id` | path | integer | yes | at least 1 | The mirror's id, from GET /api/admin/mirrors (admin_list_mirrors over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `mirror` | [`Mirror`](#mirror) or null | yes |  |  |

### GET /api/admin/theme-defaults

Default themes

The theme list everyone without their own list sees. themes is null while the built-in ones apply.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_get_theme_defaults`](mcp.md#admin_get_theme_defaults) |
| Errors | 401, 403, 404, 429, 503 |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `builtins` | integer | yes |  | Which built-in themes that list has seen (see builtins on POST /api/account/themes). |
| `themes` | array of [`Theme`](#theme) or null | yes |  | null while the built-in themes apply. |

### POST /api/admin/theme-defaults

Replace the default themes

Replace the theme list everyone without their own list sees, 1 to 40 themes in the Theme schema of the API reference. null puts the built-in themes back.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_set_theme_defaults`](mcp.md#admin_set_theme_defaults) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `builtins` | integer | no |  | Which built-in themes this list has seen: the highest since in Theme.builtIn (static/js/theme.js) when it was saved. Built-in themes added after that join the list the browser shows. Left out: 0, the first ones. |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `themes` | array of [`Theme`](#theme) or null | no |  | 1 to 40 themes. null goes back to the built-in ones. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `builtins` | integer | yes |  | Which built-in themes that list has seen (see builtins on POST /api/account/themes). |
| `ok` | boolean | yes |  |  |
| `themes` | array of [`Theme`](#theme) or null | yes |  |  |

### GET /api/admin/users

List users

Accounts, a page at a time, including disabled ones, with each one's role and which is the owner. next is the offset of the following page, or null on the last one.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_list_users`](mcp.md#admin_list_users) |
| Errors | 400, 401, 403, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `limit` | query | integer | no | 1 to 1000; default `200` | Rows to return. Default 200. |
| `offset` | query | integer | no | at least 0 | Rows to skip: the next value of the previous page. |
| `q` | query | string | no |  | Keep accounts whose name or username contains this, in any case. |
| `sort` | query | string | no | one of `display_name`, `role`, `disabled`, `created_at` | Field to sort the whole list by. Rows without it go last. |
| `dir` | query | string | no | one of `asc`, `desc` | Default asc. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `next` | integer or null | yes |  | Offset of the next page, or null on the last one. |
| `total` | integer | yes |  |  |
| `users` | array of [`User`](#user) | yes |  |  |

### POST /api/admin/users

Create an account

Make a new account and its first login link, to hand to the person. role is admin, user or viewer (reads only). account_expires_at, when given, is when the account stops working. Answers with user_id and the link.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_create_user`](mcp.md#admin_create_user) |
| Errors | 400, 401, 403, 409, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `account_expires_at` | string (date-time) or null | no |  | When the account stops working (RFC 3339). Left out: never. expires_in_minutes is the login link's expiry, not this. |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `display_name` | string | yes | 1 to 80 characters |  |
| `expires_in_minutes` | integer or null | no | 0 to 525600 | 0 never expires. Default auth.login_token_ttl_seconds for a link that works once, auth.multi_use_login_token_ttl_seconds otherwise. |
| `kind` | string | no | one of `person`, `service`; default `person` | person, the default. service is refused (403 service_account): a service account is made by Connect on the owner's API keys screen. |
| `max_uses` | integer or null | no | 0 to 1000 | Sign-ins the link allows: 1-1000, or 0 for unlimited. Default 1. |
| `role` | string | yes | one of `admin`, `user`, `viewer` |  |

**Reply 201**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `expires_at` | string (date-time) or null | yes |  | null when it never expires. |
| `expires_in_seconds` | integer | yes |  | 0 when it never expires. |
| `login_path` | string | yes |  | Path of the login link. A credential: treat it like a password. |
| `login_url` | string | no |  | The same link as a full address, on server.public_url (or a guess from the listen address). A credential: treat it like a password. Empty from the portal-only owner link. |
| `max_uses` | integer | yes |  | 0 when unlimited. |
| `unlimited` | boolean | yes |  |  |
| `user_id` | integer | yes |  |  |

### POST /api/admin/users/{user_id}/cancel-login-link

Stop an account's login link working

Void an account's live login link without making a new one: a link that went somewhere it should not have.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_cancel_login_link`](mcp.md#admin_cancel_login_link) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `user_id` | path | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |
| `removed` | integer | yes |  | Links removed: 0 or 1. |

### POST /api/admin/users/{user_id}/copy-from

Copy another account's data into this one

Copies what from_user_id made in the app (its themes and shortcuts, its files, and the app's own records) to user_id, as new records, in one step: all of it or none. Sessions, API keys, login and invite links, webhooks, the password, the PIN and two-factor are never copied. Themes and shortcuts are copied only to an account with none of its own. 409 when either account is the owner, an owner seat or a service account; the owner rule applies to both accounts. dry_run says what would be copied and writes nothing.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_copy_user_data`](mcp.md#admin_copy_user_data) |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `user_id` | path | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `dry_run` | boolean | no |  | Say what would be copied, and write nothing. |
| `from_user_id` | integer | yes | at least 1 | The account whose data is copied. user_id, in the path, receives the copy. |
| `on_name_clash` | string | no | one of `suffix`, `merge`, `skip` | A record whose name the target already has: suffix (the default) copies it with " (from <source's name>)" added; merge puts its items into the target's record of that name where the part supports it, and is suffix elsewhere; skip leaves it out. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `dry_run` | boolean | yes |  |  |
| `not_copied` | array of [`UserDataNotCopied`](#userdatanotcopied) | yes |  | The kinds of record this app never copies, and why: records shared between people. |
| `parts` | array of [`UserDataPart`](#userdatapart) | yes |  | What each part copied, in the order the app registered them. |

### POST /api/admin/users/{user_id}/delete

Delete an account

Remove an account for good, with its sessions, login link and API keys.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_delete_user`](mcp.md#admin_delete_user) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `user_id` | path | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |
| `removed` | [`Revoked`](#revoked) | yes |  |  |

### POST /api/admin/users/{user_id}/disabled

Disable or enable a user

Switch an account off (disabled: true) or back on (false). Disabling signs it out everywhere and voids its live login link; its API keys stop working while it is off. Reversible. The owner and your own account cannot be disabled.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_set_user_disabled`](mcp.md#admin_set_user_disabled) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `user_id` | path | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `disabled` | boolean | yes |  |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/admin/users/{user_id}/expiry

Set when an account expires

expires_at is when the account stops working (RFC 3339), or null for never. Once it passes the account counts as disabled: sign-in, its sessions and its keys stop, and housekeeping disables it and revokes its access. A later expiry does not re-enable an account housekeeping already disabled. It must be in the future. The owner's account never expires, nobody sets their own, and only the owner sets an admin's.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_set_user_expiry`](mcp.md#admin_set_user_expiry) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `user_id` | path | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `expires_at` | string (date-time) or null | yes |  | When the account stops working (RFC 3339), or null for never. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `expires_at` | string (date-time) or null | yes |  | null when it never expires. |
| `ok` | boolean | yes |  |  |

### POST /api/admin/users/{user_id}/reissue-login

A new login link for an account

For someone who lost their device or their link: a fresh login link for their account.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_reissue_login`](mcp.md#admin_reissue_login) |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `user_id` | path | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `expires_in_minutes` | integer or null | no | 0 to 525600 | 0 never expires. Default auth.login_token_ttl_seconds for a link that works once, auth.multi_use_login_token_ttl_seconds otherwise. |
| `max_uses` | integer or null | no | 0 to 1000 | Sign-ins the link allows: 1-1000, or 0 for unlimited. Default 1. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `expires_at` | string (date-time) or null | yes |  | null when it never expires. |
| `expires_in_seconds` | integer | yes |  | 0 when it never expires. |
| `login_path` | string | yes |  | Path of the login link. A credential: treat it like a password. |
| `login_url` | string | no |  | The same link as a full address, on server.public_url (or a guess from the listen address). A credential: treat it like a password. Empty from the portal-only owner link. |
| `max_uses` | integer | yes |  | 0 when unlimited. |
| `unlimited` | boolean | yes |  |  |

### POST /api/admin/users/{user_id}/rename

Rename someone

Change another account's display name (1-80 characters). Only the owner, or an instance admin, renames an admin. expect, when given, is the name you think it has now; if it changed meanwhile the rename is refused with the current name.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_rename_user`](mcp.md#admin_rename_user) |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `user_id` | path | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `display_name` | string | yes | 1 to 80 characters | 1-80 characters. |
| `expect` | string or null | no |  | The name you think they have. Answers 409 if it is another. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `display_name` | string | yes |  |  |
| `ok` | boolean | yes |  |  |

### POST /api/admin/users/{user_id}/reset-two-factor

Turn off an account's two-factor

For someone who lost both their phone and their recovery codes: switches their two-factor sign-in off so a login link lets them in again. Only the owner resets an admin's; the owner's is reset from a shell.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_reset_two_factor`](mcp.md#admin_reset_two_factor) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `user_id` | path | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/admin/users/{user_id}/revoke-access

Revoke a user's access

For an account that may be compromised: ends every session and voids its live login link and every API key it holds, at once.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_revoke_access`](mcp.md#admin_revoke_access) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `user_id` | path | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |
| `revoked` | [`Revoked`](#revoked) | yes |  |  |

### POST /api/admin/users/{user_id}/role

Change an account's role

Make an account an admin, an ordinary user, or a viewer, who may read but change nothing. Only the owner takes an admin's rights away; the owner is always an admin, and nobody changes their own role. Becoming an admin ends the account's sessions and live login link. Inside an instance, only the owner makes or unmakes an instance_admin, and an instance_admin may take an admin's rights away.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_set_user_role`](mcp.md#admin_set_user_role) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `user_id` | path | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `role` | string | yes | one of `instance_admin`, `admin`, `user`, `viewer` |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |
| `role` | string | yes |  |  |

### GET /api/admin/users/{user_id}/sessions

An account's signed-in devices

Where an account is signed in: every session, with when it started and was last seen. Addresses are shown to the owner and service accounts only. Nobody sees the owner's, and only the owner sees another admin's.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_list_user_sessions`](mcp.md#admin_list_user_sessions) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `user_id` | path | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |
| `limit` | query | integer | no | 1 to 1000; default `200` | Rows to return. Default 200. |
| `offset` | query | integer | no | at least 0 | Rows to skip: the next value of the previous page. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `next` | integer or null | yes |  | Offset of the next page, or null on the last one. |
| `sessions` | array of [`Session`](#session) | yes |  |  |
| `total` | integer | yes |  |  |

### POST /api/admin/users/{user_id}/sessions/{session_id}/revoke

Sign out one of an account's devices

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_revoke_user_session`](mcp.md#admin_revoke_user_session) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `user_id` | path | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |
| `session_id` | path | string | yes |  | The device's id, from GET /api/account/sessions or GET /api/admin/users/{user_id}/sessions (list_my_sessions or admin_list_user_sessions over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/admin/users/{user_id}/theme

Give an account a theme

Put one theme (the Theme schema) on another account and make it the one it uses. It starts from the list the account sees now (its own, else the defaults, else the built-in ones), replaces the theme with the same id or adds it at the end (at most 40), and saves that as the account's own list. Only the owner does this to an admin, and nobody to the owner.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_set_user_theme`](mcp.md#admin_set_user_theme) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `user_id` | path | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `theme` | [`Theme`](#theme) | yes |  | The theme to put on the account and make its pick, in the Theme schema. One with the same id replaces it. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |
| `theme_id` | string | yes |  | The theme the account now uses. |

### GET /api/admin/users/{user_id}/view-links

An account's view links

The account's view links, newest first, with what each allows and whether it still opens the account. Revoked and expired ones stay listed for 30 days.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_list_view_links`](mcp.md#admin_list_view_links) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `user_id` | path | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `links` | array of [`ViewLink`](#viewlink) | yes |  | Newest first, revoked and expired ones included for 30 days. |

### POST /api/admin/users/{user_id}/view-links

Make a view link to an account

A link that shows the account to whoever opens it, read-only, with no sign-in: what the person sees, minus their sign-in settings. It lasts 7 days and any number of visits unless you say otherwise. The owner rule applies; an owner seat and a service account have none. The path is shown only now.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_create_view_link`](mcp.md#admin_create_view_link) |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `user_id` | path | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `auto_open` | boolean | no |  | Open the view as soon as the link is visited, without the visitor pressing Open view. Needs max_uses 0 (unlimited). Default false. |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `expires_in_minutes` | integer or null | no | 0 to 525600 | 0 never expires. Default 10080 (7 days). |
| `label` | string | no | at most 80 characters | What the link is for, shown in the list of links. At most 80 characters. |
| `max_uses` | integer or null | no | 0 to 1000 | Visits the link allows: 1-1000, or 0 (the default) for unlimited. |
| `show_banner` | boolean | no |  | Show the visitor a banner saying whose account this is, read-only, with a Stop viewing button. Default false: the view is read-only either way, with nothing saying so. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `link` | [`ViewLink`](#viewlink) | yes |  |  |
| `view_path` | string | yes |  | Path of the view link. Anyone holding it sees the account read-only: treat it like a password. Shown only now. |

### POST /api/admin/users/{user_id}/view-links/{link_id}/revoke

Stop an account's view link

The link stops working, and every view it has open ends. The owner rule applies.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_revoke_view_link`](mcp.md#admin_revoke_view_link) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `user_id` | path | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |
| `link_id` | path | string | yes | 1 to 64 characters | The link's id, from the list of the account's view links. |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ended` | integer | yes |  | Views it had open, now ended. |
| `link` | [`ViewLink`](#viewlink) | yes |  |  |

### POST /api/bulk/admin/users/cancel-login-link

Stop an account's login link working, for many at once

Runs POST /api/admin/users/{user_id}/cancel-login-link once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_cancel_login_link_bulk`](mcp.md#admin_cancel_login_link_bulk) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].user_id` | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

### POST /api/bulk/admin/users/delete

Delete an account, for many at once

Runs POST /api/admin/users/{user_id}/delete once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_delete_user_bulk`](mcp.md#admin_delete_user_bulk) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].user_id` | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

### POST /api/bulk/admin/users/disabled

Disable or enable a user, for many at once

Runs POST /api/admin/users/{user_id}/disabled once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_set_user_disabled_bulk`](mcp.md#admin_set_user_disabled_bulk) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].disabled` | boolean | no |  |  |
| `items[].user_id` | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |
| `shared.disabled` | boolean | no |  |  |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

### POST /api/bulk/admin/users/reset-two-factor

Turn off an account's two-factor, for many at once

Runs POST /api/admin/users/{user_id}/reset-two-factor once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_reset_two_factor_bulk`](mcp.md#admin_reset_two_factor_bulk) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].user_id` | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

### POST /api/bulk/admin/users/revoke-access

Revoke a user's access, for many at once

Runs POST /api/admin/users/{user_id}/revoke-access once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_revoke_access_bulk`](mcp.md#admin_revoke_access_bulk) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].user_id` | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

### POST /api/bulk/admin/users/role

Change an account's role, for many at once

Runs POST /api/admin/users/{user_id}/role once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_set_user_role_bulk`](mcp.md#admin_set_user_role_bulk) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].role` | string | no | one of `instance_admin`, `admin`, `user`, `viewer` |  |
| `items[].user_id` | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |
| `shared.role` | string | no | one of `instance_admin`, `admin`, `user`, `viewer` |  |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

### POST /api/bulk/admin/users/sessions/revoke

Sign out one of an account's devices, for many at once

Runs POST /api/admin/users/{user_id}/sessions/{session_id}/revoke once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_revoke_user_session_bulk`](mcp.md#admin_revoke_user_session_bulk) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].session_id` | string | yes |  | The device's id, from GET /api/account/sessions or GET /api/admin/users/{user_id}/sessions (list_my_sessions or admin_list_user_sessions over MCP). |
| `items[].user_id` | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

## Invite links

| Method | Path | Summary | Who may call |
|---|---|---|---|
| GET | [`/api/admin/invite-links`](#get-apiadmininvite-links) | List invite links | browser session or API key, admins |
| POST | [`/api/admin/invite-links`](#post-apiadmininvite-links) | Create an invite link | browser session or API key, admins |
| POST | [`/api/admin/invite-links/{link_id}/delete`](#post-apiadmininvite-linkslink_iddelete) | Delete an invite link | browser session or API key, admins |
| POST | [`/api/admin/invite-links/{link_id}/limits`](#post-apiadmininvite-linkslink_idlimits) | Change an invite link's places and expiry | browser session or API key, admins |
| POST | [`/api/admin/invite-links/{link_id}/rename`](#post-apiadmininvite-linkslink_idrename) | Rename an invite link | browser session or API key, admins |
| POST | [`/api/admin/invite-links/{link_id}/restore`](#post-apiadmininvite-linkslink_idrestore) | Undo deleting an invite link | browser session or API key, admins |
| POST | [`/api/admin/invite-links/{link_id}/revoke`](#post-apiadmininvite-linkslink_idrevoke) | Switch off an invite link | browser session or API key, admins |
| POST | [`/api/admin/invite-links/{link_id}/switch-on`](#post-apiadmininvite-linkslink_idswitch-on) | Switch an invite link back on | browser session or API key, admins |
| POST | [`/api/bulk/admin/invite-links/delete`](#post-apibulkadmininvite-linksdelete) | Delete an invite link, for many at once | browser session or API key, admins |
| POST | [`/api/bulk/admin/invite-links/restore`](#post-apibulkadmininvite-linksrestore) | Undo deleting an invite link, for many at once | browser session or API key, admins |
| POST | [`/api/bulk/admin/invite-links/revoke`](#post-apibulkadmininvite-linksrevoke) | Switch off an invite link, for many at once | browser session or API key, admins |
| POST | [`/api/bulk/admin/invite-links/switch-on`](#post-apibulkadmininvite-linksswitch-on) | Switch an invite link back on, for many at once | browser session or API key, admins |
| POST | [`/api/join/claim`](#post-apijoinclaim) | Sign in as an existing account | anyone |
| POST | [`/api/join/create`](#post-apijoincreate) | Join as a new account | anyone |
| POST | [`/api/join/info`](#post-apijoininfo) | What an invite link is | anyone |
| POST | [`/api/join/match`](#post-apijoinmatch) | Accounts matching a name | anyone |

### GET /api/admin/invite-links

List invite links

Group invite links, a page at a time: label, places used and left, expiry, and whether each still works. The links themselves are never shown again after creation. next is the offset of the following page, or null on the last one.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_list_invite_links`](mcp.md#admin_list_invite_links) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `limit` | query | integer | no | 1 to 1000; default `200` | Rows to return. Default 200. |
| `offset` | query | integer | no | at least 0 | Rows to skip: the next value of the previous page. |
| `q` | query | string | no |  | Keep links whose label or maker contains this, in any case. |
| `sort` | query | string | no | one of `label`, `used`, `expires_at` | Field to sort the whole list by. Rows without it go last. |
| `dir` | query | string | no | one of `asc`, `desc` | Default asc. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `invite_links` | array of [`InviteLink`](#invitelink) | yes |  |  |
| `next` | integer or null | yes |  | Offset of the next page, or null on the last one. |
| `total` | integer | yes |  |  |

### POST /api/admin/invite-links

Create an invite link

One link for a group: each person who opens it joins as a new account with role (user, the default, or viewer), up to max_uses people, for days days.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_create_invite_link`](mcp.md#admin_create_invite_link) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `days` | integer | yes | 1 to 365 |  |
| `label` | string | yes | 1 to 80 characters |  |
| `max_uses` | integer | yes | 1 to 1000 |  |
| `role` | string | no | one of `user`, `viewer`; default `user` | The role each person who joins gets: user, or viewer (reads only). |

**Reply 201**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `created_by` | integer | yes |  |  |
| `created_by_name` | string | no |  |  |
| `expires_at` | string (date-time) | yes |  |  |
| `id` | string | yes |  |  |
| `join_path` | string | yes |  | The link to hand out, shown in this response only. A credential: treat it like a password. |
| `label` | string | yes |  |  |
| `live` | boolean | yes |  |  |
| `max_uses` | integer | yes |  |  |
| `remaining` | integer | yes |  |  |
| `revoked` | boolean | yes |  |  |
| `role` | string | yes | one of `user`, `viewer` | The role each person who joins gets. |
| `used` | integer | yes |  |  |

### POST /api/admin/invite-links/{link_id}/delete

Delete an invite link

Take an invite link off the list and stop it working. The accounts it made stay.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_delete_invite_link`](mcp.md#admin_delete_invite_link) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `link_id` | path | string | yes |  | The link's id, from GET /api/admin/invite-links (admin_list_invite_links over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/admin/invite-links/{link_id}/limits

Change an invite link's places and expiry

Set how many people the link may take in (never fewer than have joined) and, when days is given, a new expiry counted from now. The link then counts as this key's: revoking the key switches it off.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_set_invite_link_limits`](mcp.md#admin_set_invite_link_limits) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `link_id` | path | string | yes |  | The link's id, from GET /api/admin/invite-links (admin_list_invite_links over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `days` | integer or null | no | 1 to 365 | Counted from now. Leave out to keep the expiry. |
| `max_uses` | integer | yes | 1 to 1000 | Not fewer than have joined. |

**Reply 200**: Success

[`InviteLink`](#invitelink).

### POST /api/admin/invite-links/{link_id}/rename

Rename an invite link

Change the label people see on an invite link's join page (1-80 characters). expect, when given, is the label you think it has now.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_rename_invite_link`](mcp.md#admin_rename_invite_link) |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `link_id` | path | string | yes |  | The link's id, from GET /api/admin/invite-links (admin_list_invite_links over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `expect` | string or null | no |  | The label you think it has. Answers 409 if it has another. |
| `label` | string | yes | 1 to 80 characters | 1-80 characters. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `label` | string | yes |  |  |
| `ok` | boolean | yes |  |  |

### POST /api/admin/invite-links/{link_id}/restore

Undo deleting an invite link

Bring back an invite link deleted in the last few minutes, working as before. The link then counts as this key's: revoking the key switches it off.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_restore_invite_link`](mcp.md#admin_restore_invite_link) |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `link_id` | path | string | yes |  | The link's id, from GET /api/admin/invite-links (admin_list_invite_links over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

[`InviteLink`](#invitelink).

### POST /api/admin/invite-links/{link_id}/revoke

Switch off an invite link

Stop an invite link from letting anyone else join or sign in through it. Accounts it already made keep working. Cannot be switched back on.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_revoke_invite_link`](mcp.md#admin_revoke_invite_link) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `link_id` | path | string | yes |  | The link's id, from GET /api/admin/invite-links (admin_list_invite_links over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/admin/invite-links/{link_id}/switch-on

Switch an invite link back on

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_switch_on_invite_link`](mcp.md#admin_switch_on_invite_link) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `link_id` | path | string | yes |  | The link's id, from GET /api/admin/invite-links (admin_list_invite_links over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

[`InviteLink`](#invitelink).

### POST /api/bulk/admin/invite-links/delete

Delete an invite link, for many at once

Runs POST /api/admin/invite-links/{link_id}/delete once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_delete_invite_link_bulk`](mcp.md#admin_delete_invite_link_bulk) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].link_id` | string | yes |  | The link's id, from GET /api/admin/invite-links (admin_list_invite_links over MCP). |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

### POST /api/bulk/admin/invite-links/restore

Undo deleting an invite link, for many at once

Runs POST /api/admin/invite-links/{link_id}/restore once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_restore_invite_link_bulk`](mcp.md#admin_restore_invite_link_bulk) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].link_id` | string | yes |  | The link's id, from GET /api/admin/invite-links (admin_list_invite_links over MCP). |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

### POST /api/bulk/admin/invite-links/revoke

Switch off an invite link, for many at once

Runs POST /api/admin/invite-links/{link_id}/revoke once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_revoke_invite_link_bulk`](mcp.md#admin_revoke_invite_link_bulk) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].link_id` | string | yes |  | The link's id, from GET /api/admin/invite-links (admin_list_invite_links over MCP). |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

### POST /api/bulk/admin/invite-links/switch-on

Switch an invite link back on, for many at once

Runs POST /api/admin/invite-links/{link_id}/switch-on once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`admin_switch_on_invite_link_bulk`](mcp.md#admin_switch_on_invite_link_bulk) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].link_id` | string | yes |  | The link's id, from GET /api/admin/invite-links (admin_list_invite_links over MCP). |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

### POST /api/join/claim

Sign in as an existing account

|  |  |
|---|---|
| Who may call | anyone |
| Errors | 400, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `credential` | string | yes |  |  |
| `display_name` | string | no |  |  |
| `pin` | string | no |  |  |
| `user_id` | integer | no |  |  |

**Reply 200**: Success

[`Joined`](#joined).

### POST /api/join/create

Join as a new account

|  |  |
|---|---|
| Who may call | anyone |
| Errors | 400, 403, 404, 409, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `credential` | string | yes |  |  |
| `display_name` | string | no |  |  |
| `pin` | string | no |  |  |
| `user_id` | integer | no |  |  |

**Reply 201**: Success

[`Joined`](#joined).

### POST /api/join/info

What an invite link is

|  |  |
|---|---|
| Who may call | anyone |
| Errors | 400, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `credential` | string | yes |  |  |
| `display_name` | string | no |  |  |
| `pin` | string | no |  |  |
| `user_id` | integer | no |  |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `label` | string | yes |  |  |
| `remaining` | integer | yes |  |  |

### POST /api/join/match

Accounts matching a name

|  |  |
|---|---|
| Who may call | anyone |
| Errors | 400, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `credential` | string | yes |  |  |
| `display_name` | string | no |  |  |
| `pin` | string | no |  |  |
| `user_id` | integer | no |  |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `can_create` | boolean | yes |  |  |
| `matches` | array of object | yes |  |  |
| `matches[].display_name` | string | yes |  |  |
| `matches[].has_pin` | boolean | yes |  |  |
| `matches[].id` | integer | yes |  |  |

## Owner

| Method | Path | Summary | Who may call |
|---|---|---|---|
| GET | [`/api/owner/jobs`](#get-apiownerjobs) | Background jobs | browser session only, the owner |
| POST | [`/api/owner/jobs/{name}/run`](#post-apiownerjobsnamerun) | Run a job now | browser session only, the owner |
| GET | [`/api/owner/logs/days`](#get-apiownerlogsdays) | The days on record | browser session only, instance admins and the owner |
| GET | [`/api/owner/logs/days/{date}`](#get-apiownerlogsdaysdate) | One day's entries | browser session only, instance admins and the owner |
| POST | [`/api/owner/logs/days/{date}/delete`](#post-apiownerlogsdaysdatedelete) | Delete one day | browser session only, the owner |
| GET | [`/api/owner/logs/days/{date}/download`](#get-apiownerlogsdaysdatedownload) | One day's entries as a file | browser session only, instance admins and the owner |
| GET | [`/api/owner/logs/ip-names`](#get-apiownerlogsip-names) | What the owner calls addresses | browser session only, instance admins and the owner |
| POST | [`/api/owner/logs/ip-names`](#post-apiownerlogsip-names) | Name an address or a range, or rename one | browser session only, instance admins and the owner |
| POST | [`/api/owner/logs/ip-names/delete`](#post-apiownerlogsip-namesdelete) | Take a name off an address or a range | browser session only, instance admins and the owner |
| POST | [`/api/owner/logs/prune`](#post-apiownerlogsprune) | Apply the retention rules now | browser session only, the owner |
| GET | [`/api/owner/logs/stream`](#get-apiownerlogsstream) | New log entries as they happen | browser session only, instance admins and the owner |
| GET | [`/api/owner/portal`](#get-apiownerportal) | ProjectPortal's accounts | browser session only, the owner |
| POST | [`/api/owner/portal/connect`](#post-apiownerportalconnect) | Connect ProjectPortal | browser session only, the owner |
| POST | [`/api/owner/portal/disconnect`](#post-apiownerportaldisconnect) | Disconnect ProjectPortal | browser session only, the owner |
| POST | [`/api/owner/portal/owner-sign-in`](#post-apiownerportalowner-sign-in) | Let ProjectPortal sign you in | browser session only, the owner |
| GET | [`/api/owner/settings`](#get-apiownersettings) | config.yaml, as a form | browser session only, the owner |
| POST | [`/api/owner/settings`](#post-apiownersettings) | Save settings | browser session only, the owner |
| POST | [`/api/owner/users/{user_id}/password-access`](#post-apiownerusersuser_idpassword-access) | Allow or block an account's password | browser session only, instance admins and the owner |
| POST | [`/api/portal/owner-login-link`](#post-apiportalowner-login-link) | A login link for the owner, for ProjectPortal | API key only, admins |

### GET /api/owner/jobs

Background jobs

|  |  |
|---|---|
| Who may call | browser session only, the owner |
| Errors | 404, 429, 503 |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `jobs` | array of [`Job`](#job) | yes |  |  |

### POST /api/owner/jobs/{name}/run

Run a job now

|  |  |
|---|---|
| Who may call | browser session only, the owner |
| Errors | 400, 403, 404, 409, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `name` | path | string | yes |  | The job's name, from GET /api/owner/jobs. |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 202**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### GET /api/owner/logs/days

The days on record

|  |  |
|---|---|
| Who may call | browser session only, instance admins and the owner |
| Errors | 400, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `q` | query | string | no |  | The Logs screen's search. |

**Reply 200**: Success

[`LogDays`](#logdays).

### GET /api/owner/logs/days/{date}

One day's entries

|  |  |
|---|---|
| Who may call | browser session only, instance admins and the owner |
| Errors | 400, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `date` | path | string | yes |  | The day's date, from GET /api/owner/logs/days. |
| `q` | query | string | no |  | The Logs screen's search. |
| `before` | query | integer or null | no | at least 0 |  |
| `limit` | query | integer | no | 1 to 1000; default `200` | Rows to return. Default 200. |

**Reply 200**: Success

[`LogDay`](#logday).

### POST /api/owner/logs/days/{date}/delete

Delete one day

|  |  |
|---|---|
| Who may call | browser session only, the owner |
| Errors | 400, 403, 404, 409, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `date` | path | string | yes |  | The day's date, from GET /api/owner/logs/days. |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `deleted` | boolean | yes |  |  |

### GET /api/owner/logs/days/{date}/download

One day's entries as a file

|  |  |
|---|---|
| Who may call | browser session only, instance admins and the owner |
| Errors | 400, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `date` | path | string | yes |  | The day's date, from GET /api/owner/logs/days. |

**Reply 200**: Success

Text, as `application/x-ndjson`.

### GET /api/owner/logs/ip-names

What the owner calls addresses

|  |  |
|---|---|
| Who may call | browser session only, instance admins and the owner |
| Errors | 403, 404, 429, 503 |

**Reply 200**: Success

[`IPNames`](#ipnames).

### POST /api/owner/logs/ip-names

Name an address or a range, or rename one

|  |  |
|---|---|
| Who may call | browser session only, instance admins and the owner |
| Errors | 400, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `name` | string | yes | 1 to 80 characters |  |
| `target` | string | yes | e.g. `10.0.0.0/24` | An address, or a range such as 10.0.0.0/24. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `name` | string | yes |  |  |
| `target` | string | yes |  |  |

### POST /api/owner/logs/ip-names/delete

Take a name off an address or a range

|  |  |
|---|---|
| Who may call | browser session only, instance admins and the owner |
| Errors | 400, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `target` | string | yes | e.g. `10.0.0.0/24` | An address, or a range such as 10.0.0.0/24. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `deleted` | boolean | yes |  |  |

### POST /api/owner/logs/prune

Apply the retention rules now

|  |  |
|---|---|
| Who may call | browser session only, the owner |
| Errors | 400, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

[`PruneResult`](#pruneresult).

### GET /api/owner/logs/stream

New log entries as they happen

|  |  |
|---|---|
| Who may call | browser session only, instance admins and the owner |
| Errors | 400, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `q` | query | string | no |  | The Logs screen's search. |

**Reply 200**: Success

Text, as `text/event-stream`.

### GET /api/owner/portal

ProjectPortal's accounts

The service accounts ProjectPortal works through, each with its live keys and when they expire.

|  |  |
|---|---|
| Who may call | browser session only, the owner |
| Errors | 404, 429, 503 |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `accounts` | array of [`PortalAccount`](#portalaccount) | yes |  | Every service account, oldest first. |

### POST /api/owner/portal/connect

Connect ProjectPortal

Makes the service account named name (ProjectPortal when left out) if there is none, and one admin key for it, lasting days (1-365), that may make keys for other accounts and never makes sign-in links for other admins. owner_sign_in true also lets it sign you, the owner, in. Answers with the key and its credential, shown only now: paste it into ProjectPortal as this app's admin key.

|  |  |
|---|---|
| Who may call | browser session only, the owner |
| Errors | 400, 403, 404, 409, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `days` | integer | yes | 1 to 365 | How long the key lasts, in days. |
| `name` | string | no | 1 to 80 characters; default `ProjectPortal` | The service account's name. Left out: ProjectPortal. |
| `owner_sign_in` | boolean or null | no |  | true lets the account sign you, the owner, in (owner_sign_in); false stops it. Left out: unchanged. |

**Reply 201**: Success

[`NewAPIKey`](#newapikey).

### POST /api/owner/portal/disconnect

Disconnect ProjectPortal

Revokes every key of the service account user_id, and with them every key and link those keys made. The account stays, with no way in, until Connect gives it a key again.

|  |  |
|---|---|
| Who may call | browser session only, the owner |
| Errors | 400, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `user_id` | integer | yes |  | The service account. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |
| `revoked` | integer | yes |  | Its keys revoked. The keys and links they made went with them. |

### POST /api/owner/portal/owner-sign-in

Let ProjectPortal sign you in

on true lets the service account user_id make one-time, 15-minute login links for you, the owner, so Join and Open in ProjectPortal sign you in as yourself. on false stops it. Links it already made still work until used or expired; Disconnect voids them.

|  |  |
|---|---|
| Who may call | browser session only, the owner |
| Errors | 400, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `on` | boolean | yes |  | true lets it make one-time login links for you; false stops it. |
| `user_id` | integer | yes | at least 1 | The service account. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### GET /api/owner/settings

config.yaml, as a form

|  |  |
|---|---|
| Who may call | browser session only, the owner |
| Errors | 404, 429, 503 |

**Reply 200**: Success

[`SettingsSnapshot`](#settingssnapshot).

### POST /api/owner/settings

Save settings

|  |  |
|---|---|
| Who may call | browser session only, the owner |
| Errors | 400, 403, 404, 409, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `changes` | object | yes |  | Setting paths and their new values. |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `version` | string | yes |  |  |

**Reply 200**: Success

[`SettingsResult`](#settingsresult).

### POST /api/owner/users/{user_id}/password-access

Allow or block an account's password

|  |  |
|---|---|
| Who may call | browser session only, instance admins and the owner |
| Errors | 400, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `user_id` | path | integer | yes | at least 1 | The account's id, from GET /api/admin/users (admin_list_users over MCP). |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `allowed` | boolean | yes |  |  |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |
| `password_blocked` | boolean | yes |  |  |

### POST /api/portal/owner-login-link

A login link for the owner, for ProjectPortal

Only a service account's key, and only once the owner switched on "Sign me in from ProjectPortal" for that account (403 otherwise). Answers a login link for the owner that works once, for 15 minutes, and user_id, the owner's id here. Two-factor sign-in still asks for a code.

|  |  |
|---|---|
| Who may call | API key only, admins |
| MCP tool | None, HTTP only: ProjectPortal's own call: a way in as the owner is never an agent's tool. |
| Errors | 400, 401, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `expires_at` | string (date-time) or null | yes |  | null when it never expires. |
| `expires_in_seconds` | integer | yes |  | 0 when it never expires. |
| `login_path` | string | yes |  | Path of the login link. A credential: treat it like a password. |
| `login_url` | string | no |  | The same link as a full address, on server.public_url (or a guess from the listen address). A credential: treat it like a password. Empty from the portal-only owner link. |
| `max_uses` | integer | yes |  | 0 when unlimited. |
| `unlimited` | boolean | yes |  |  |
| `user_id` | integer | yes |  | The owner's account id here. |

## Monitoring

| Method | Path | Summary | Who may call |
|---|---|---|---|
| GET | [`/api/api.json`](#get-apiapijson) | This document | browser session or API key, anyone signed in |
| GET | [`/api/api.md`](#get-apiapimd) | The API reference as Markdown tables for people | browser session or API key, anyone signed in |
| GET | [`/api/health`](#get-apihealth) | Is the process up | anyone |
| GET | [`/api/mcp.json`](#get-apimcpjson) | The MCP tools: every tool /mcp has, its arguments, and the route it stands for | browser session or API key, anyone signed in |
| GET | [`/api/mcp.md`](#get-apimcpmd) | The MCP tools as Markdown tables for people | browser session or API key, anyone signed in |
| GET | [`/api/ready`](#get-apiready) | Can the server do real work | anyone |
| GET | [`/mcp`](#get-mcp) | Refused: this server has no stream | anyone |
| POST | [`/mcp`](#post-mcp) | Model Context Protocol, at the key's role | API key only, anyone signed in |
| DELETE | [`/mcp`](#delete-mcp) | Refused: this server keeps no sessions | anyone |

### GET /api/api.json

This document

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: The API reference itself; GET /api/mcp.json is the MCP one. |
| Errors | 401, 404, 429, 503 |

**Reply 200**: Success

An empty object.

### GET /api/api.md

The API reference as Markdown tables for people

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: The API reference itself, for people; GET /api/api.json is the same as JSON. |
| Errors | 401, 404, 429, 503 |

**Reply 200**: Success

Text, as `text/markdown`.

### GET /api/health

Is the process up

|  |  |
|---|---|
| Who may call | anyone |
| Errors | 429, 503 |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### GET /api/mcp.json

The MCP tools: every tool /mcp has, its arguments, and the route it stands for

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: The MCP reference itself; tools/list gives the same list. |
| Errors | 401, 404, 429, 503 |

**Reply 200**: Success

An empty object.

### GET /api/mcp.md

The MCP tools as Markdown tables for people

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: The MCP reference itself, for people; tools/list gives the same list. |
| Errors | 401, 404, 429, 503 |

**Reply 200**: Success

Text, as `text/markdown`.

### GET /api/ready

Can the server do real work

|  |  |
|---|---|
| Who may call | anyone |
| Errors | 429, 503 |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### GET /mcp

Refused: this server has no stream

|  |  |
|---|---|
| Who may call | anyone |
| Errors | 404, 429, 503 |

**Reply 405**: Success

### POST /mcp

Model Context Protocol, at the key's role

|  |  |
|---|---|
| Who may call | API key only, anyone signed in |
| MCP tool | None, HTTP only: The MCP endpoint itself. |
| Errors | 400, 401, 403, 404, 429, 503 |

**Request body**

An empty object.

**Reply 200**: Success

An empty object.

### DELETE /mcp

Refused: this server keeps no sessions

|  |  |
|---|---|
| Who may call | anyone |
| Errors | 404, 429, 503 |

**Reply 405**: Success

## AIS

| Method | Path | Summary | Who may call |
|---|---|---|---|
| GET | [`/api/ais/auto`](#get-apiaisauto) | Auto runs on the server | browser session or API key, anyone signed in |
| GET | [`/api/ais/auto/defaults`](#get-apiaisautodefaults) | Auto mode defaults | browser session or API key, anyone signed in |
| GET | [`/api/ais/auto/{run_id}`](#get-apiaisautorun_id) | One auto run | browser session or API key, anyone signed in |
| POST | [`/api/ais/auto/{run_id}/cancel`](#post-apiaisautorun_idcancel) | Stop an auto run | browser session or API key, anyone signed in |
| GET | [`/api/ais/batches`](#get-apiaisbatches) | Every batch with its progress | browser session or API key, anyone signed in |
| POST | [`/api/ais/batches`](#post-apiaisbatches) | Create a batch | browser session or API key, anyone signed in |
| POST | [`/api/ais/batches/import`](#post-apiaisbatchesimport) | Import a batch backup | browser session or API key, admins |
| POST | [`/api/ais/batches/import/missing`](#post-apiaisbatchesimportmissing) | Add the images a batch import was missing | browser session or API key, admins |
| POST | [`/api/ais/batches/move`](#post-apiaisbatchesmove) | File batches in a folder | browser session or API key, admins |
| POST | [`/api/ais/batches/order`](#post-apiaisbatchesorder) | Set the batches' priority order | browser session or API key, admins |
| POST | [`/api/ais/batches/path`](#post-apiaisbatchespath) | Create a batch from a folder on this computer | browser session only, admins |
| POST | [`/api/ais/batches/upload`](#post-apiaisbatchesupload) | Create a batch from an uploaded folder | browser session or API key, anyone signed in |
| GET | [`/api/ais/batches/{batch_id}`](#get-apiaisbatchesbatch_id) | One batch | browser session or API key, anyone signed in |
| POST | [`/api/ais/batches/{batch_id}/activity`](#post-apiaisbatchesbatch_idactivity) | Report an auto run on a batch | browser session or API key, anyone signed in |
| POST | [`/api/ais/batches/{batch_id}/adds/{add_id}/randomize`](#post-apiaisbatchesbatch_idaddsadd_idrandomize) | Re-randomize one folder's names | browser session or API key, admins |
| POST | [`/api/ais/batches/{batch_id}/archive`](#post-apiaisbatchesbatch_idarchive) | Archive or unarchive a batch | browser session or API key, anyone signed in |
| POST | [`/api/ais/batches/{batch_id}/assign`](#post-apiaisbatchesbatch_idassign) | Split a batch among people | browser session or API key, admins |
| POST | [`/api/ais/batches/{batch_id}/auto`](#post-apiaisbatchesbatch_idauto) | Start an auto run | browser session or API key, anyone signed in |
| GET | [`/api/ais/batches/{batch_id}/backup`](#get-apiaisbatchesbatch_idbackup) | What a backup ZIP holds besides the image files | browser session or API key, admins |
| GET | [`/api/ais/batches/{batch_id}/channels`](#get-apiaisbatchesbatch_idchannels) | A batch's channels | browser session or API key, anyone signed in |
| POST | [`/api/ais/batches/{batch_id}/delete`](#post-apiaisbatchesbatch_iddelete) | Delete a batch | browser session or API key, anyone signed in |
| POST | [`/api/ais/batches/{batch_id}/done`](#post-apiaisbatchesbatch_iddone) | Mark an image done or not done | browser session or API key, anyone signed in |
| POST | [`/api/ais/batches/{batch_id}/fill-areas`](#post-apiaisbatchesbatch_idfill-areas) | Fill in missing AIS areas | browser session or API key, anyone signed in |
| POST | [`/api/ais/batches/{batch_id}/include`](#post-apiaisbatchesbatch_idinclude) | Include or exclude an image | browser session or API key, anyone signed in |
| GET | [`/api/ais/batches/{batch_id}/layouts`](#get-apiaisbatchesbatch_idlayouts) | A batch's channel layouts | browser session or API key, anyone signed in |
| POST | [`/api/ais/batches/{batch_id}/layouts`](#post-apiaisbatchesbatch_idlayouts) | Set a batch's channel roles | browser session or API key, anyone signed in |
| POST | [`/api/ais/batches/{batch_id}/path`](#post-apiaisbatchesbatch_idpath) | Add a folder on this computer to a batch | browser session only, admins |
| POST | [`/api/ais/batches/{batch_id}/rename`](#post-apiaisbatchesbatch_idrename) | Rename a batch | browser session or API key, anyone signed in |
| POST | [`/api/ais/batches/{batch_id}/reset`](#post-apiaisbatchesbatch_idreset) | Reset a batch's results | browser session or API key, admins |
| GET | [`/api/ais/batches/{batch_id}/status`](#get-apiaisbatchesbatch_idstatus) | Each image's progress in a batch | browser session or API key, anyone signed in |
| POST | [`/api/ais/batches/{batch_id}/translation`](#post-apiaisbatchesbatch_idtranslation) | Load a batch's translation file | browser session or API key, admins |
| GET | [`/api/ais/batches/{batch_id}/translation.txt`](#get-apiaisbatchesbatch_idtranslationtxt) | The batch's __Translation.txt (admins) | browser session or API key, admins |
| GET | [`/api/ais/batches/{batch_id}/treatments`](#get-apiaisbatchesbatch_idtreatments) | Each image's original name, saved treatment and guessed one (admins) | browser session or API key, admins |
| POST | [`/api/ais/batches/{batch_id}/treatments`](#post-apiaisbatchesbatch_idtreatments) | Save a batch's treatments | browser session or API key, admins |
| POST | [`/api/ais/batches/{batch_id}/upload`](#post-apiaisbatchesbatch_idupload) | Add images to a batch | browser session or API key, anyone signed in |
| POST | [`/api/ais/compare`](#post-apiaiscompare) | Compare treatments across batches | browser session or API key, admins |
| POST | [`/api/ais/detect`](#post-apiaisdetect) | Find every AIS on an image (auto mode) | browser session or API key, anyone signed in |
| POST | [`/api/ais/files`](#post-apiaisfiles) | Upload an image (TIFF or .czi) | browser session or API key, anyone signed in |
| GET | [`/api/ais/files/{sha}/channel/{index}.png`](#get-apiaisfilesshachannelindexpng) | One .czi channel, for the viewer | browser session or API key, anyone signed in |
| GET | [`/api/ais/files/{sha}/channel/{index}.tif`](#get-apiaisfilesshachannelindextif) | One .czi channel, its data as a 16-bit TIFF, for exports | browser session or API key, anyone signed in |
| GET | [`/api/ais/files/{sha}/channels`](#get-apiaisfilesshachannels) | A .czi's channels | browser session or API key, anyone signed in |
| GET | [`/api/ais/files/{sha}/composite.png`](#get-apiaisfilesshacompositepng) | A .czi's channels merged in their display colors, for exports | browser session or API key, anyone signed in |
| GET | [`/api/ais/files/{sha}/file`](#get-apiaisfilesshafile) | The stored file itself (a .czi or TIFF as it was added), for exports | browser session or API key, anyone signed in |
| POST | [`/api/ais/files/{sha}/pair`](#post-apiaisfilesshapair) | Guess each AIS's soma end and soma, and the soma ellipses | browser session or API key, anyone signed in |
| GET | [`/api/ais/files/{sha}/processed.tif`](#get-apiaisfilesshaprocessedtif) | A .czi's processed AIS channel as a TIFF (what tracing uses), for exports | browser session or API key, anyone signed in |
| GET | [`/api/ais/files/{sha}/slice/{index}.png`](#get-apiaisfilesshasliceindexpng) | One slice of a Z-stack, for the viewer's Z slider | browser session or API key, anyone signed in |
| GET | [`/api/ais/files/{sha}/somata`](#get-apiaisfilesshasomata) | A .czi's soma outlines | browser session or API key, anyone signed in |
| GET | [`/api/ais/files/{sha}/thumb.png`](#get-apiaisfilesshathumbpng) | An image's thumbnail | browser session or API key, anyone signed in |
| GET | [`/api/ais/files/{sha}/view.png`](#get-apiaisfilesshaviewpng) | An image for the viewer | browser session or API key, anyone signed in |
| GET | [`/api/ais/folders`](#get-apiaisfolders) | The Batches screen's folders | browser session or API key, anyone signed in |
| POST | [`/api/ais/folders`](#post-apiaisfolders) | Create a folder | browser session or API key, admins |
| POST | [`/api/ais/folders/order`](#post-apiaisfoldersorder) | Set the order of one folder's folders | browser session or API key, admins |
| POST | [`/api/ais/folders/{folder_id}/delete`](#post-apiaisfoldersfolder_iddelete) | Delete a folder | browser session or API key, admins |
| POST | [`/api/ais/folders/{folder_id}/move`](#post-apiaisfoldersfolder_idmove) | Move a folder into another | browser session or API key, admins |
| POST | [`/api/ais/folders/{folder_id}/rename`](#post-apiaisfoldersfolder_idrename) | Rename a folder | browser session or API key, admins |
| POST | [`/api/ais/local/channels`](#post-apiaislocalchannels) | Find channel layouts in a folder on this computer | browser session only, admins |
| POST | [`/api/ais/local/choose`](#post-apiaislocalchoose) | Pick a folder on this computer | browser session only, admins |
| POST | [`/api/ais/local/list`](#post-apiaislocallist) | List a folder on this computer | browser session only, admins |
| POST | [`/api/ais/local/matlab`](#post-apiaislocalmatlab) | Verify an image in MATLAB on this computer | browser session only, admins |
| POST | [`/api/ais/local/open`](#post-apiaislocalopen) | Open a file on this computer | browser session only, admins |
| POST | [`/api/ais/local/reveal`](#post-apiaislocalreveal) | Show a file in Finder | browser session only, admins |
| POST | [`/api/ais/local/stacks`](#post-apiaislocalstacks) | Find Z-stacks in a folder on this computer | browser session only, admins |
| GET | [`/api/ais/local/status`](#get-apiaislocalstatus) | Whether folders on this computer and MATLAB are available | browser session or API key, anyone signed in |
| POST | [`/api/ais/matlab/bundle`](#post-apiaismatlabbundle) | Download a MATLAB replay zip | browser session or API key, anyone signed in |
| GET | [`/api/ais/matlab/helper/download/{platform}`](#get-apiaismatlabhelperdownloadplatform) | The helper for one OS and CPU, from helper/build.sh | browser session or API key, anyone signed in |
| GET | [`/api/ais/matlab/helper/jobs/{job_id}/bundle`](#get-apiaismatlabhelperjobsjob_idbundle) | The claimed run's zip, built now rather than held in memory waiting | API key only, anyone signed in |
| POST | [`/api/ais/matlab/helper/jobs/{job_id}/done`](#post-apiaismatlabhelperjobsjob_iddone) | Report what the helper launched | API key only, anyone signed in |
| POST | [`/api/ais/matlab/helper/key`](#post-apiaismatlabhelperkey) | Make a MATLAB helper key | browser session only, anyone signed in |
| GET | [`/api/ais/matlab/helper/next`](#get-apiaismatlabhelpernext) | The helper's next run | API key only, anyone signed in |
| POST | [`/api/ais/matlab/send`](#post-apiaismatlabsend) | Send a MATLAB run to your helper | browser session only, anyone signed in |
| GET | [`/api/ais/measure-types`](#get-apiaismeasure-types) | The team's measurement types for the Measure tool's Type picker | browser session or API key, anyone signed in |
| POST | [`/api/ais/measure-types`](#post-apiaismeasure-types) | Set the measurement types | browser session or API key, admins |
| GET | [`/api/ais/measurements`](#get-apiaismeasurements) | Recorded measurements | browser session or API key, anyone signed in |
| POST | [`/api/ais/measurements`](#post-apiaismeasurements) | Record a measurement | browser session or API key, anyone signed in |
| POST | [`/api/ais/measurements/{measurement_id}/delete`](#post-apiaismeasurementsmeasurement_iddelete) | Delete a measurement | browser session or API key, anyone signed in |
| POST | [`/api/ais/measurements/{measurement_id}/update`](#post-apiaismeasurementsmeasurement_idupdate) | Change a measurement | browser session or API key, anyone signed in |
| GET | [`/api/ais/report`](#get-apiaisreport) | The batch report as JSON | browser session or API key, anyone signed in |
| GET | [`/api/ais/results`](#get-apiaisresults) | Accepted AIS | browser session or API key, anyone signed in |
| POST | [`/api/ais/results`](#post-apiaisresults) | Accept an AIS | browser session or API key, anyone signed in |
| POST | [`/api/ais/results/import`](#post-apiaisresultsimport) | Import results | browser session or API key, anyone signed in |
| POST | [`/api/ais/results/{result_id}/delete`](#post-apiaisresultsresult_iddelete) | Delete an accepted AIS | browser session or API key, anyone signed in |
| POST | [`/api/ais/results/{result_id}/soma`](#post-apiaisresultsresult_idsoma) | Set an accepted AIS's soma | browser session or API key, anyone signed in |
| POST | [`/api/ais/results/{result_id}/update`](#post-apiaisresultsresult_idupdate) | Change an accepted AIS | browser session or API key, anyone signed in |
| POST | [`/api/ais/trace`](#post-apiaistrace) | Trace an AIS from a click (ais_auto.m) | browser session or API key, anyone signed in |
| GET | [`/api/ais/trash`](#get-apiaistrash) | The Batches screen's trash | browser session or API key, anyone signed in |
| POST | [`/api/ais/trash/{trash_id}/purge`](#post-apiaistrashtrash_idpurge) | Delete from the trash for good | browser session or API key, admins |
| POST | [`/api/ais/trash/{trash_id}/restore`](#post-apiaistrashtrash_idrestore) | Restore from the trash | browser session or API key, anyone signed in |
| POST | [`/api/bulk/ais/batches/archive`](#post-apibulkaisbatchesarchive) | Archive or unarchive a batch, for many at once | browser session or API key, anyone signed in |
| POST | [`/api/bulk/ais/batches/assign`](#post-apibulkaisbatchesassign) | Split a batch among people, for many at once | browser session or API key, admins |
| POST | [`/api/bulk/ais/batches/delete`](#post-apibulkaisbatchesdelete) | Delete a batch, for many at once | browser session or API key, anyone signed in |
| POST | [`/api/bulk/ais/batches/done`](#post-apibulkaisbatchesdone) | Mark an image done or not done, for many at once | browser session or API key, anyone signed in |
| POST | [`/api/bulk/ais/batches/reset`](#post-apibulkaisbatchesreset) | Reset a batch's results, for many at once | browser session or API key, admins |
| POST | [`/api/bulk/ais/measurements/delete`](#post-apibulkaismeasurementsdelete) | Delete a measurement, for many at once | browser session or API key, anyone signed in |
| POST | [`/api/bulk/ais/measurements/update`](#post-apibulkaismeasurementsupdate) | Change a measurement, for many at once | browser session or API key, anyone signed in |
| POST | [`/api/bulk/ais/results/delete`](#post-apibulkaisresultsdelete) | Delete an accepted AIS, for many at once | browser session or API key, anyone signed in |
| POST | [`/api/bulk/ais/results/update`](#post-apibulkaisresultsupdate) | Change an accepted AIS, for many at once | browser session or API key, anyone signed in |
| POST | [`/api/bulk/ais/trash/purge`](#post-apibulkaistrashpurge) | Delete from the trash for good, for many at once | browser session or API key, admins |
| POST | [`/api/bulk/ais/trash/restore`](#post-apibulkaistrashrestore) | Restore from the trash, for many at once | browser session or API key, anyone signed in |

### GET /api/ais/auto

Auto runs on the server

The auto runs the server has done since it started, newest first. ?batch=<id> narrows them.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`list_auto_runs`](mcp.md#list_auto_runs) |
| Errors | 400, 401, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch` | query | integer | no |  | A batch id: only its runs. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `runs` | array of [`AutoRun`](#autorun) | yes |  | Newest first. |

### GET /api/ais/auto/defaults

Auto mode defaults

What a run uses unless it says otherwise (static/js/settings.js defaults), and what it may set: general, ranges, methods, starts, threshold, settings, engines, z_methods.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`auto_defaults`](mcp.md#auto_defaults) |
| Errors | 401, 429, 503 |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `engines` | array of any | yes |  | Each null (the original port) or fast (app/analysis/fast.py). |
| `general` | object | yes |  | Settings' general fields and their defaults. |
| `methods` | array of string | yes |  |  |
| `ranges` | map of array of number | yes |  | The [lowest, highest] each number in general may be. |
| `settings` | object | yes |  | The method's settings and their defaults. |
| `starts` | array of string | yes |  |  |
| `threshold` | number | yes |  |  |
| `z_methods` | array of string | yes |  | The Z-stack length methods ready to use. |

### GET /api/ais/auto/{run_id}

One auto run

How far the run has got: state (queued, running, finished, stopped, failed), done, total, found, hidden, saved, errors.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`get_auto_run`](mcp.md#get_auto_run) |
| Errors | 400, 401, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `run_id` | path | string | yes |  |  |

**Reply 200**: Success

[`AutoRun`](#autorun).

### POST /api/ais/auto/{run_id}/cancel

Stop an auto run

Stops after the image it is on; what it saved stays. Whoever started it, or an admin.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`cancel_auto_run`](mcp.md#cancel_auto_run) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `run_id` | path | string | yes |  |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

[`AutoRun`](#autorun).

### GET /api/ais/batches

Every batch with its progress

Every batch with its progress: uploads, completion, per assignee, and any auto run going on (the Batches screen polls this as its monitor).

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`list_batches`](mcp.md#list_batches) |
| Errors | 401, 429, 503 |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `batches` | array of object | yes |  |  |
| `batches[].activity` | array of object | yes |  | Auto runs going on in people's browsers. |
| `batches[].activity[].at` | string | yes |  |  |
| `batches[].activity[].done` | integer | yes |  |  |
| `batches[].activity[].kind` | string | yes | one of `auto` |  |
| `batches[].activity[].name` | string | yes |  |  |
| `batches[].activity[].state` | string | yes | one of `running`, `paused`, `finished`, `stopped` |  |
| `batches[].activity[].total` | integer | yes |  |  |
| `batches[].activity[].user_id` | integer | yes |  |  |
| `batches[].adds` | array of object | yes |  | Each time images were added, with added_by_name. |
| `batches[].ais` | integer | yes |  |  |
| `batches[].archived_at` | string or null | yes |  |  |
| `batches[].assignees` | array of object | yes |  |  |
| `batches[].assignees[].ais` | integer | yes |  |  |
| `batches[].assignees[].completed` | integer | yes |  |  |
| `batches[].assignees[].images` | integer | yes |  |  |
| `batches[].assignees[].last_at` | string or null | yes |  | When an AIS on their images was last accepted or edited. |
| `batches[].assignees[].name` | string | yes |  |  |
| `batches[].assignees[].percent` | number | yes |  |  |
| `batches[].assignees[].user_id` | integer | yes |  |  |
| `batches[].auto` | integer | yes |  |  |
| `batches[].completed` | integer | yes |  |  |
| `batches[].created_at` | string | yes |  |  |
| `batches[].created_by` | integer | yes |  |  |
| `batches[].created_by_name` | string | yes |  |  |
| `batches[].duplicates` | integer | yes |  |  |
| `batches[].earlier` | integer | yes |  | Images from before adds were recorded. |
| `batches[].files` | integer | yes |  |  |
| `batches[].folder_id` | integer or null | yes |  |  |
| `batches[].id` | integer | yes |  |  |
| `batches[].images` | integer | yes |  |  |
| `batches[].included` | integer | yes |  |  |
| `batches[].mine` | object or null | yes |  |  |
| `batches[].mine.ais` | integer | yes |  |  |
| `batches[].mine.completed` | integer | yes |  |  |
| `batches[].mine.images` | integer | yes |  |  |
| `batches[].mine.last_at` | string or null | yes |  | When an AIS on their images was last accepted or edited. |
| `batches[].mine.name` | string | yes |  |  |
| `batches[].mine.percent` | number | yes |  |  |
| `batches[].mine.user_id` | integer | yes |  |  |
| `batches[].name` | string | yes |  |  |
| `batches[].path` | string or null | yes |  | An Open-path batch's folder. |
| `batches[].position` | integer | yes |  |  |
| `batches[].randomized` | boolean | yes |  |  |
| `batches[].source` | string | yes | one of `upload`, `path` |  |
| `batches[].stored` | integer | yes |  | Of files, how many the server can show. |
| `batches[].treatments` | array of array of any | no |  | Admins: [[name, images], ...], most images first. |
| `batches[].unnamed` | integer | yes |  |  |
| `batches[].untreated` | integer | no |  | Admins: included images with no treatment. |
| `batches[].updated_at` | string | yes |  |  |
| `folders` | array of object | yes |  |  |
| `folders[].created_at` | string | yes |  |  |
| `folders[].created_by` | integer | yes |  |  |
| `folders[].id` | integer | yes |  |  |
| `folders[].name` | string | yes |  |  |
| `folders[].parent_id` | integer or null | yes |  | null at the top. |
| `folders[].position` | integer | yes |  |  |
| `folders[].updated_at` | string | yes |  |  |

### POST /api/ais/batches

Create a batch

Body: {name}: an empty batch, its images added afterwards.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`create_batch`](mcp.md#create_batch) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `folder_id` | integer or null | no |  | The folder to put it in; null for the top. |
| `name` | string | yes |  |  |

**Reply 200**: The batch record: its images (each file with stored, and for admins the original names), adds, assignment, skipped, created_by_name, assignee_names, adder_names and excluded.

An empty object.

### POST /api/ais/batches/import

Import a batch backup

Body: one batch of a backup ({format, version, users, batch, results}), which becomes a new batch.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | None, HTTP only: A backup zip: MCP messages are JSON, and clients cap their size. Send it over HTTP with the same key. |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `batch` | object | yes |  |  |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `format` | string | yes | one of `ais-batch-backup` |  |
| `measurements` | array of object | no |  |  |
| `results` | array of object | yes |  |  |
| `users` | map of string | no |  | user id -> name, in the backup. |
| `version` | integer | yes | one of `1` |  |

**Reply 200**: The batch record: its images (each file with stored, and for admins the original names), adds, assignment, skipped, created_by_name, assignee_names, adder_names and excluded.

An empty object.

### POST /api/ais/batches/import/missing

Add the images a batch import was missing

Body: {shas}. Which of a backup's files the store does not have yet, to upload with POST /api/ais/files before importing.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | None, HTTP only: A backup zip: MCP messages are JSON, and clients cap their size. Send it over HTTP with the same key. |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `shas` | array of string | yes |  | sha-256 hex digests, at most 200000. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `missing` | array of string | yes |  | Those of shas the server does not have. |

### POST /api/ais/batches/move

File batches in a folder

Body: {ids, folder_id}: those batches into that folder, null for the top (admins).

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`move_batches`](mcp.md#move_batches) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `folder_id` | integer or null | yes |  | null for the top. |
| `ids` | array of integer | yes |  |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `moved` | integer | yes |  | How many of ids were there to move. |

### POST /api/ais/batches/order

Set the batches' priority order

Body: {ids}: the team's priority order, first on top (admins).

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`order_batches`](mcp.md#order_batches) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `ids` | array of integer | yes |  |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/ais/batches/path

Create a batch from a folder on this computer

Body: {path}: an Open-path batch, hashed and recorded by the server.

|  |  |
|---|---|
| Who may call | browser session only, admins |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `channels` | array of object or null | no |  | Channel roles per layout. |
| `channels[].layout` | object | yes |  | {kind, names}: a layout as GET .../layouts gives it. |
| `channels[].roles` | array of object | yes |  | One per channel: exactly one ais, at most one soma. |
| `channels[].roles[].label` | string | yes |  | The channel's name; empty unless role is other. |
| `channels[].roles[].role` | string | yes | one of `ais`, `soma`, `other` |  |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `czi_stack` | object or null | no |  |  |
| `czi_stack.apotome` | string | no | one of `sectioned`, `widefield` | How ApoTome phases become slices. Default sectioned. |
| `path` | string | yes |  | A folder on this machine. |
| `randomize` | boolean | no |  | Blind the names. Default true. |
| `stack` | object or null | no |  |  |
| `stack.pixel_um` | number | yes |  |  |
| `stack.plane` | integer | yes | 0 to 3 | The channel of each slice that is the AIS. |
| `stack.z_step_um` | number | yes |  |  |

**Reply 200**: The batch record: its images (each file with stored, and for admins the original names), adds, assignment, skipped, created_by_name, assignee_names, adder_names and excluded.

An empty object.

### POST /api/ais/batches/upload

Create a batch from an uploaded folder

Body: {name, files: [{name, rel, sha, size}], translations?: [{dir, text}]} -- a folder picked in the browser, hashed there. Upload the files afterwards with POST /api/ais/files.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`create_batch_from_files`](mcp.md#create_batch_from_files) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `channels` | array of object or null | no |  | Channel roles per layout. |
| `channels[].layout` | object | yes |  | {kind, names}: a layout as GET .../layouts gives it. |
| `channels[].roles` | array of object | yes |  | One per channel: exactly one ais, at most one soma. |
| `channels[].roles[].label` | string | yes |  | The channel's name; empty unless role is other. |
| `channels[].roles[].role` | string | yes | one of `ais`, `soma`, `other` |  |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `czi_stack` | object or null | no |  |  |
| `czi_stack.apotome` | string | no | one of `sectioned`, `widefield` | How ApoTome phases become slices. Default sectioned. |
| `files` | array of object | yes |  | 1 to 5000. |
| `files[].layout` | object | no |  | Its channels as the browser read them. |
| `files[].modified` | string | no |  | When it was last changed, ISO. |
| `files[].name` | string | yes |  |  |
| `files[].rel` | string | no |  | Its path under the folder picked. Default name. |
| `files[].sha` | string | yes |  | sha-256, hex. |
| `files[].size` | integer | no |  |  |
| `files[].zstack` | object | no |  | A .czi with more than one slice: what it says of itself. |
| `files[].zstack.phases` | integer | no | at least 1 | Its ApoTome grid phases; 1 (the default) without. |
| `files[].zstack.pixel_um` | number or null | yes |  | Its X scaling; null without, when stack's is used. |
| `files[].zstack.slices` | integer | yes | at least 2 | Its Z planes. |
| `files[].zstack.z_step_um` | number or null | yes |  | Its Z scaling; null without, when stack's is used. |
| `name` | string | yes |  |  |
| `randomize` | boolean | no |  | Blind the names. Default true. |
| `stack` | object or null | no |  |  |
| `stack.pixel_um` | number | yes |  |  |
| `stack.plane` | integer | yes | 0 to 3 | The channel of each slice that is the AIS. |
| `stack.z_step_um` | number | yes |  |  |
| `translations` | array of object | no |  |  |
| `translations[].dir` | string | yes |  |  |
| `translations[].text` | string | yes |  | A __Translation.txt's contents. |

**Reply 200**: The batch record: its images (each file with stored, and for admins the original names), adds, assignment, skipped, created_by_name, assignee_names, adder_names and excluded.

An empty object.

### GET /api/ais/batches/{batch_id}

One batch

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`get_batch`](mcp.md#get_batch) |
| Errors | 400, 401, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |

**Reply 200**: The batch record: its images (each file with stored, and for admins the original names), adds, assignment, skipped, created_by_name, assignee_names, adder_names and excluded.

An empty object.

### POST /api/ais/batches/{batch_id}/activity

Report an auto run on a batch

Body: {kind: "auto", state, done, total}: how far this person's auto run on the batch has got, so everyone's Batches screen can show it.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: The Process screen reporting that someone is working on a batch, not an action. |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `done` | integer | yes | at least 0 |  |
| `kind` | string | yes | one of `auto` |  |
| `state` | string | yes | one of `running`, `paused`, `finished`, `stopped` |  |
| `total` | integer | yes | 0 to 5000 |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `at` | string | yes |  |  |
| `done` | integer | yes |  |  |
| `kind` | string | yes | one of `auto` |  |
| `state` | string | yes | one of `running`, `paused`, `finished`, `stopped` |  |
| `total` | integer | yes |  |  |
| `user_id` | integer | yes |  |  |

### POST /api/ais/batches/{batch_id}/adds/{add_id}/randomize

Re-randomize one folder's names

New random names for one folder of the batch (admins); its results, done marks, exclusions and assignment move with them.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`rerandomize_add`](mcp.md#rerandomize_add) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |
| `add_id` | path | string | yes |  | An add's id, or earlier for the images from before adds were recorded. |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: The batch record: its images (each file with stored, and for admins the original names), adds, assignment, skipped, created_by_name, assignee_names, adder_names and excluded. Plus renamed and measured: images renamed, and AIS that moved with them.

An empty object.

### POST /api/ais/batches/{batch_id}/archive

Archive or unarchive a batch

Body: {archived}: archive the batch (hidden, results kept) or bring it back.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`archive_batch`](mcp.md#archive_batch) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `archived` | boolean | yes |  |  |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: The batch record: its images (each file with stored, and for admins the original names), adds, assignment, skipped, created_by_name, assignee_names, adder_names and excluded.

An empty object.

### POST /api/ais/batches/{batch_id}/assign

Split a batch among people

Body: {shares: [{user_id, percent}]}: split the batch among these people (admins). An empty list clears the assignment.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`assign_batch`](mcp.md#assign_batch) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `shares` | array of object | yes |  |  |
| `shares[].percent` | number | yes |  | Above 0; the shares are scaled to sum 100. |
| `shares[].user_id` | integer | yes |  |  |

**Reply 200**: The batch record: its images (each file with stored, and for admins the original names), adds, assignment, skipped, created_by_name, assignee_names, adder_names and excluded.

An empty object.

### POST /api/ais/batches/{batch_id}/auto

Start an auto run

Body: {general?, settings?, threshold?, engine?, skip_done?, mark_done?, images?}: auto mode over the batch's included images, run by the server, each AIS the filters keep saved as the browser's review "all" saves it. Answers at once with the run (409 while one is going on the batch). See app/analysis/auto_runner.py.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`start_auto_run`](mcp.md#start_auto_run) |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `engine` | string | no | one of `fast` |  |
| `general` | object or null | no |  | Settings' general fields (auto_method, fitted_min_length, ...). |
| `images` | array of string or null | no |  | Only these image keys. |
| `mark_done` | boolean | no |  | Default false. |
| `settings` | object or null | no |  | The method's (pixconv, smooth, ...). |
| `skip_done` | boolean or null | no |  | Leave out images with an AIS or a done mark. Default: general's auto_skip_done. |
| `threshold` | number or null | no | 0 to 1 |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `batch_id` | integer | yes |  |  |
| `choices` | object | yes |  |  |
| `choices.engine` | string or null | yes |  |  |
| `choices.general` | object | yes |  |  |
| `choices.settings` | object | yes |  |  |
| `choices.threshold` | number | yes |  |  |
| `created_at` | string | yes |  |  |
| `current` | string or null | yes |  | The image being worked on. |
| `done` | integer | yes |  |  |
| `errors` | array of object | yes |  |  |
| `errors[].error` | string | yes |  |  |
| `errors[].image` | string or null | yes |  |  |
| `finished_at` | string or null | yes |  |  |
| `found` | integer | yes |  |  |
| `hidden` | integer | yes |  |  |
| `id` | string | yes |  |  |
| `images` | array of string | yes |  | The image keys it goes through, in order. |
| `mark_done` | boolean | yes |  |  |
| `marked_done` | integer | yes |  |  |
| `saved` | integer | yes |  |  |
| `skip_done` | boolean | yes |  |  |
| `started_at` | string or null | yes |  |  |
| `state` | string | yes | one of `queued`, `running`, `finished`, `stopped`, `failed` |  |
| `total` | integer | yes |  |  |
| `user_id` | integer | yes |  |  |

### GET /api/ais/batches/{batch_id}/backup

What a backup ZIP holds besides the image files

What a backup ZIP holds besides the image files. Admins only: it has the original names in it.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`get_backup`](mcp.md#get_backup) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |

**Reply 200**: {format, version, users, stored, batch, results, measurements}: what POST /api/ais/batches/import takes.

An empty object.

### GET /api/ais/batches/{batch_id}/channels

A batch's channels

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`batch_channels`](mcp.md#batch_channels) |
| Errors | 400, 401, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `channels` | array of object | yes |  |  |
| `channels[].color` | string | yes |  |  |
| `channels[].files` | integer | yes |  | How many files have it. |
| `channels[].name` | string | yes |  |  |
| `czis` | integer | yes |  | Included .czi files. |
| `unread` | integer | yes |  | Of those, the ones not stored or not readable. |

### POST /api/ais/batches/{batch_id}/delete

Delete a batch

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: Deleting a whole batch is kept out of agents' reach on purpose. |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |
| `trash_id` | integer | yes |  | Its entry in GET /api/ais/trash. |

### POST /api/ais/batches/{batch_id}/done

Mark an image done or not done

Body: {image, done}: mark an image done by hand (shared progress).

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`set_image_done`](mcp.md#set_image_done) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `done` | boolean | yes |  |  |
| `image` | string | yes |  | The image's key. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `skipped` | array of string | yes |  | The keys of every image now marked done. |

### POST /api/ais/batches/{batch_id}/fill-areas

Fill in missing AIS areas

Body: {after?: result id, limit?: 1-50 (default 10), with_soma?: only AIS whose soma distance has been measured}: fill in the area (and on a Z-stack the volume) of the batch's accepted AIS that have none, tracing each again from its saved clicks, threshold and settings; only an AIS that comes out on the same pixels is filled in, and nothing else about it changes. A few at a time: call again with after until remaining is 0. {filled, failed: [result ids], after, remaining}.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`fill_missing_areas`](mcp.md#fill_missing_areas) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `after` | integer | no | at least 0 | A result id. Default 0. |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `limit` | integer | no | 1 to 50 | Default 10. |
| `with_soma` | boolean | no |  | Only AIS whose soma distance has been measured. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `after` | integer | yes |  | Give it back as after. |
| `failed` | array of integer | yes |  | Result ids not filled in. |
| `filled` | integer | yes |  |  |
| `remaining` | integer | yes |  |  |

### POST /api/ais/batches/{batch_id}/include

Include or exclude an image

Body: {keys, included}: include these images, or leave them out, for the whole team.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`set_images_included`](mcp.md#set_images_included) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `included` | boolean | yes |  |  |
| `keys` | array of string | yes |  |  |

**Reply 200**: The batch record: its images (each file with stored, and for admins the original names), adds, assignment, skipped, created_by_name, assignee_names, adder_names and excluded.

An empty object.

### GET /api/ais/batches/{batch_id}/layouts

A batch's channel layouts

?add=<id>: the channel layouts of a batch's images, or one add's: each with its channel names, colours, how many images, the roles in use and how many already have results; stacks: its Z-stacks' {count, z_step_um, pixel_um, mixed}, or null; pixel: its other images' {count, pixel_um (null: Settings', 40x by default), mixed}, or null.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`get_channel_layouts`](mcp.md#get_channel_layouts) |
| Errors | 400, 401, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |
| `add` | query | integer | no | at least 1 | Only this add's images. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `images` | integer | yes |  |  |
| `layouts` | array of object | yes |  |  |
| `layouts[].colors` | array of string or null | yes |  |  |
| `layouts[].count` | integer | yes |  |  |
| `layouts[].layout` | object | yes |  | {kind, names}. |
| `layouts[].results` | integer | yes |  | Images with this layout that have results. |
| `layouts[].roles` | array of object | yes |  |  |
| `layouts[].roles[].label` | string | yes |  | The channel's name; empty unless role is other. |
| `layouts[].roles[].role` | string | yes | one of `ais`, `soma`, `other` |  |
| `pixel` | object or null | yes |  |  |
| `pixel.count` | integer | yes |  |  |
| `pixel.mixed` | boolean | yes |  |  |
| `pixel.pixel_um` | number or null | yes |  | null: Settings', 40x by default. |
| `stacks` | object or null | yes |  |  |
| `stacks.count` | integer | yes |  |  |
| `stacks.from_file` | integer | yes |  | How many are .czi files, calibrated from the file. |
| `stacks.mixed` | boolean | yes |  |  |
| `stacks.pixel_um` | number | yes |  |  |
| `stacks.z_step_um` | number | yes |  |  |
| `unread` | integer | yes |  |  |

### POST /api/ais/batches/{batch_id}/layouts

Set a batch's channel roles

Body: {add?, channels: [{layout, roles}], stack?: {z_step_um, pixel_um}, pixel_um?: number or null}: which channel is the AIS, soma/dendrite or other, for the images of a batch (or one add) with those layouts, its Z-stacks' slice spacing and pixel size, and the microns per pixel its other images are measured with (null: back to the 40x default; left out: unchanged). Answers with the batch and the keys of the images now traced from other channels or calibration.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`set_channel_roles`](mcp.md#set_channel_roles) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `add` | integer or null | no |  | Only this add's images. |
| `channels` | array of object | yes |  |  |
| `channels[].layout` | object | yes |  | {kind, names}: a layout as GET .../layouts gives it. |
| `channels[].roles` | array of object | yes |  | One per channel: exactly one ais, at most one soma. |
| `channels[].roles[].label` | string | yes |  | The channel's name; empty unless role is other. |
| `channels[].roles[].role` | string | yes | one of `ais`, `soma`, `other` |  |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `pixel_um` | number or null | no |  | null: back to the 40x default; left out: unchanged. |
| `stack` | object or null | no |  |  |
| `stack.pixel_um` | number | yes |  |  |
| `stack.z_step_um` | number | yes |  |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `batch` | object | yes |  | The batch record: its images (each file with stored, and for admins the original names), adds, assignment, skipped, created_by_name, assignee_names, adder_names and excluded. |
| `changed` | array of string | yes |  | Keys of the images now traced from other channels or calibration. |

### POST /api/ais/batches/{batch_id}/path

Add a folder on this computer to a batch

Body: {path}: a folder on this machine added to an existing batch.

|  |  |
|---|---|
| Who may call | browser session only, admins |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `channels` | array of object or null | no |  | Channel roles per layout. |
| `channels[].layout` | object | yes |  | {kind, names}: a layout as GET .../layouts gives it. |
| `channels[].roles` | array of object | yes |  | One per channel: exactly one ais, at most one soma. |
| `channels[].roles[].label` | string | yes |  | The channel's name; empty unless role is other. |
| `channels[].roles[].role` | string | yes | one of `ais`, `soma`, `other` |  |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `czi_stack` | object or null | no |  |  |
| `czi_stack.apotome` | string | no | one of `sectioned`, `widefield` | How ApoTome phases become slices. Default sectioned. |
| `path` | string | yes |  | A folder on this machine. |
| `randomize` | boolean | no |  | Blind the names. Default true. |
| `stack` | object or null | no |  |  |
| `stack.pixel_um` | number | yes |  |  |
| `stack.plane` | integer | yes | 0 to 3 | The channel of each slice that is the AIS. |
| `stack.z_step_um` | number | yes |  |  |

**Reply 200**: The batch record: its images (each file with stored, and for admins the original names), adds, assignment, skipped, created_by_name, assignee_names, adder_names and excluded.

An empty object.

### POST /api/ais/batches/{batch_id}/rename

Rename a batch

Body: {name}. Its accepted AIS carry the new name too.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`rename_batch`](mcp.md#rename_batch) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `name` | string | yes |  |  |

**Reply 200**: The batch record: its images (each file with stored, and for admins the original names), adds, assignment, skipped, created_by_name, assignee_names, adder_names and excluded.

An empty object.

### POST /api/ais/batches/{batch_id}/reset

Reset a batch's results

Body: {scope: all | auto}: delete the batch's results (admins), to run it again. The Batches screen offers a backup export first.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`reset_batch_auto`](mcp.md#reset_batch_auto) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `scope` | string | yes | one of `all`, `auto` |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `batch` | object | yes |  | The batch record: its images (each file with stored, and for admins the original names), adds, assignment, skipped, created_by_name, assignee_names, adder_names and excluded. |
| `deleted` | integer | yes |  | AIS deleted. |
| `trash_id` | integer or null | yes |  | null when nothing went. |

### GET /api/ais/batches/{batch_id}/status

Each image's progress in a batch

Per image: files on the server, accepted AIS, done, duplicate, assignee.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`batch_status`](mcp.md#batch_status) |
| Errors | 400, 401, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `id` | integer | yes |  |  |
| `images` | array of object | yes |  |  |
| `images[].add_id` | integer or null | yes |  |  |
| `images[].ais` | integer | yes |  |  |
| `images[].assignee` | integer or null | yes |  |  |
| `images[].assignee_name` | string | yes |  |  |
| `images[].auto` | integer | yes |  |  |
| `images[].cell` | string | yes |  |  |
| `images[].dir` | string | yes |  |  |
| `images[].done` | boolean | yes |  |  |
| `images[].dup_of` | string or null | yes |  | The key of the image it duplicates. |
| `images[].files` | integer | yes |  |  |
| `images[].included` | boolean | yes |  |  |
| `images[].key` | string | yes |  |  |
| `images[].original_key` | string | no |  | Admins, for a blinded image. |
| `images[].stored` | integer | yes |  |  |

### POST /api/ais/batches/{batch_id}/translation

Load a batch's translation file

Body: {text}: a __Translation.txt for a batch blinded somewhere else (admins): the original names of the files it names.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`load_translation`](mcp.md#load_translation) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `text` | string | yes |  | A __Translation.txt's contents. |

**Reply 200**: The batch record: its images (each file with stored, and for admins the original names), adds, assignment, skipped, created_by_name, assignee_names, adder_names and excluded. Plus named and unnamed: how many images it named, and how many are still without.

An empty object.

### GET /api/ais/batches/{batch_id}/translation.txt

The batch's __Translation.txt (admins)

The batch's __Translation.txt (admins): original/random per file.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`get_translation`](mcp.md#get_translation) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |

**Reply 200**: Success

Text, as `text/plain`.

### GET /api/ais/batches/{batch_id}/treatments

Each image's original name, saved treatment and guessed one (admins)

Each image's original name, saved treatment and guessed one (admins).

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`get_treatments`](mcp.md#get_treatments) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `treatments` | array of object | yes |  |  |
| `treatments[].folder` | string | yes |  |  |
| `treatments[].guess` | string | yes |  |  |
| `treatments[].guess_key` | string | yes |  |  |
| `treatments[].guess_written` | string | yes |  |  |
| `treatments[].included` | boolean | yes |  |  |
| `treatments[].key` | string | yes |  |  |
| `treatments[].original` | string | yes |  | The image's original name. |
| `treatments[].treatment` | string | yes |  | Saved; empty if none. |

### POST /api/ais/batches/{batch_id}/treatments

Save a batch's treatments

Body: {treatments: {key: name}} (admins); "" takes one off.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`set_treatments`](mcp.md#set_treatments) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `treatments` | map of string | yes |  | Image key -> treatment; "" takes one off. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `treatments` | array of object | yes |  |  |
| `treatments[].folder` | string | yes |  |  |
| `treatments[].guess` | string | yes |  |  |
| `treatments[].guess_key` | string | yes |  |  |
| `treatments[].guess_written` | string | yes |  |  |
| `treatments[].included` | boolean | yes |  |  |
| `treatments[].key` | string | yes |  |  |
| `treatments[].original` | string | yes |  | The image's original name. |
| `treatments[].treatment` | string | yes |  | Saved; empty if none. |

### POST /api/ais/batches/{batch_id}/upload

Add images to a batch

Body: {files: [{name, rel, sha, size, modified?}], randomize?, add_name?, translations?: [{dir, text}]}: more files picked in the browser for an existing batch, named by any __Translation.txt picked with them, blinded unless randomize is false. Upload them afterwards as for a new one.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`add_files_to_batch`](mcp.md#add_files_to_batch) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch_id` | path | integer | yes | at least 1 |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `add_name` | string | no |  |  |
| `channels` | array of object or null | no |  | Channel roles per layout. |
| `channels[].layout` | object | yes |  | {kind, names}: a layout as GET .../layouts gives it. |
| `channels[].roles` | array of object | yes |  | One per channel: exactly one ais, at most one soma. |
| `channels[].roles[].label` | string | yes |  | The channel's name; empty unless role is other. |
| `channels[].roles[].role` | string | yes | one of `ais`, `soma`, `other` |  |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `czi_stack` | object or null | no |  |  |
| `czi_stack.apotome` | string | no | one of `sectioned`, `widefield` | How ApoTome phases become slices. Default sectioned. |
| `files` | array of object | yes |  | 1 to 5000. |
| `files[].layout` | object | no |  | Its channels as the browser read them. |
| `files[].modified` | string | no |  | When it was last changed, ISO. |
| `files[].name` | string | yes |  |  |
| `files[].rel` | string | no |  | Its path under the folder picked. Default name. |
| `files[].sha` | string | yes |  | sha-256, hex. |
| `files[].size` | integer | no |  |  |
| `files[].zstack` | object | no |  | A .czi with more than one slice: what it says of itself. |
| `files[].zstack.phases` | integer | no | at least 1 | Its ApoTome grid phases; 1 (the default) without. |
| `files[].zstack.pixel_um` | number or null | yes |  | Its X scaling; null without, when stack's is used. |
| `files[].zstack.slices` | integer | yes | at least 2 | Its Z planes. |
| `files[].zstack.z_step_um` | number or null | yes |  | Its Z scaling; null without, when stack's is used. |
| `randomize` | boolean | no |  | Blind the names. Default true. |
| `stack` | object or null | no |  |  |
| `stack.pixel_um` | number | yes |  |  |
| `stack.plane` | integer | yes | 0 to 3 | The channel of each slice that is the AIS. |
| `stack.z_step_um` | number | yes |  |  |
| `translations` | array of object | no |  |  |
| `translations[].dir` | string | yes |  |  |
| `translations[].text` | string | yes |  | A __Translation.txt's contents. |

**Reply 200**: The batch record: its images (each file with stored, and for admins the original names), adds, assignment, skipped, created_by_name, assignee_names, adder_names and excluded.

An empty object.

### POST /api/ais/compare

Compare treatments across batches

Body: {batch_ids, labels?, tests?, units?, design?, sheets?, plots?}: the batches' measurements grouped by treatment, and with two or more, tested and plotted (admins: it has the original names and treatments). sheets: true adds comparison.xlsx's sheets as JSON ({columns, rows} each) and then keeps the SVG plots only with plots: true. See app/analysis/compare.py and report.py.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`compare_batches`](mcp.md#compare_batches) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `batch_ids` | array of integer | yes |  |  |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `design` | any | no |  | The two-way ANOVA's factors. |
| `labels` | any | no |  |  |
| `plots` | boolean | no |  | With sheets: keep the SVG plots. Default true. |
| `sheets` | boolean | no |  | Add comparison.xlsx's sheets. Default false. |
| `tests` | array of string or null | no |  | The stats rows; every one when left out. |
| `units` | array of string or null | no |  | The stats rows; every one when left out. |

**Reply 200**: {measures, treatments, images, values, groups, pooled, stats, dropped, plots}, and sheets with sheets: true.

An empty object.

### POST /api/ais/detect

Find every AIS on an image (auto mode)

Auto mode. Body: {processed, raw?, threshold?, settings?, start?, exclude?: [[[x, y], ...], ...], engine?: "fast"}. Every AIS found on the image without a click (app/analysis/detect.py); start is both | brighter | dimmer | soma (a .czi only) | fitted | fitted2 | learned, exclude the traces already accepted on it.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`detect_image`](mcp.md#detect_image) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `engine` | string | no | one of `fast` |  |
| `exclude` | array of array of array of integer or null | no |  | The traces already accepted, each [[x, y], ...]. |
| `processed` | string | yes |  | The traced image's sha. |
| `raw` | string or null | no |  | The raw image's sha, for a TIFF pair. |
| `settings` | object | no |  | The method's settings; missing ones are the original's. |
| `start` | string | no | one of `both`, `brighter`, `dimmer`, `soma`, `fitted`, `fitted2`, `learned` |  |
| `threshold` | number | no | 0 to 1 | Default 0.01; 0 is Otsu. |
| `z_method` | string | no |  | On a Z-stack: how its 3D length is measured. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `candidates` | array of object | yes |  | Each a trace's answer, plus seed, filter and soma_gap_um. |
| `components` | integer | yes |  |  |
| `failed` | integer | yes |  |  |
| `known` | integer | yes |  |  |
| `merged` | integer | yes |  |  |
| `somata` | array of array of array of integer | no |  | The soma outlines, when it found any. |

### POST /api/ais/files

Upload an image (TIFF or .czi)

The file's bytes as application/octet-stream with the CSRF token in X-CSRF-Token (what the page sends: no base64, no JSON parse of a 6 MB string), or JSON {data: base64} like every other POST.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`upload_instructions`](mcp.md#upload_instructions), [`files_stored`](mcp.md#files_stored) |
| Errors | 400, 401, 403, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `X-CSRF-Token` | header | string | no |  | From GET /api/me. Browser sessions only. |

**Request body**

Raw bytes, as `application/octet-stream`.

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `czi` | boolean | yes |  |  |
| `dtype` | string | yes |  | The pixels' numpy type, uint16 say. |
| `height` | integer | yes |  |  |
| `sha256` | string | yes |  |  |
| `width` | integer | yes |  |  |

### GET /api/ais/files/{sha}/channel/{index}.png

One .czi channel, for the viewer

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: Viewer images for the Process screen; get_image gives an agent the processed view. |
| Errors | 400, 401, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `sha` | path | string | yes |  | The file's sha-256, as POST /api/ais/files answered. |
| `index` | path | integer | yes | at least 0 | 0-based. |

**Reply 200**: Success

Text, as `image/png`.

### GET /api/ais/files/{sha}/channel/{index}.tif

One .czi channel, its data as a 16-bit TIFF, for exports

One .czi channel, its data as a 16-bit TIFF, for exports.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: File bytes: MCP messages are JSON, and clients cap their size. Fetch it over HTTP with the same key. |
| Errors | 400, 401, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `sha` | path | string | yes |  | The file's sha-256, as POST /api/ais/files answered. |
| `index` | path | integer | yes | at least 0 | 0-based. |

**Reply 200**: Success

Text, as `image/tiff`.

### GET /api/ais/files/{sha}/channels

A .czi's channels

A .czi's channels [{index, name, color}] for the channel buttons; [] for a TIFF.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: Viewer detail for the Process screen's channel picker; get_batch names each image's files. |
| Errors | 400, 401, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `sha` | path | string | yes |  | The file's sha-256, as POST /api/ais/files answered. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `channels` | array of object | yes |  |  |
| `channels[].color` | string | yes |  | #rrggbb. |
| `channels[].index` | integer | yes |  |  |
| `channels[].name` | string | yes |  |  |

### GET /api/ais/files/{sha}/composite.png

A .czi's channels merged in their display colors, for exports

A .czi's channels merged in their display colors, for exports.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: Reached through get_image with kind composite. |
| Errors | 400, 401, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `sha` | path | string | yes |  | The file's sha-256, as POST /api/ais/files answered. |

**Reply 200**: Success

Text, as `image/png`.

### GET /api/ais/files/{sha}/file

The stored file itself (a .czi or TIFF as it was added), for exports

The stored file itself (a .czi or TIFF as it was added), for exports.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: File bytes: MCP messages are JSON, and clients cap their size. Fetch it over HTTP with the same key. |
| Errors | 400, 401, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `sha` | path | string | yes |  | The file's sha-256, as POST /api/ais/files answered. |

**Reply 200**: Success: image/tiff for a TIFF, else application/octet-stream.

Raw bytes, as `application/octet-stream`.

### POST /api/ais/files/{sha}/pair

Guess each AIS's soma end and soma, and the soma ellipses

Body {pixel_um, traces: [{id, pixels}], split?, soma?: {min_um, max_um, roundness}}: for each accepted AIS on the image, the Measure tool's guess (app/analysis/pairing.py): which end starts at the soma (the thicker), the soma in front of it, and B on that soma's ellipse (the largest inside it the soma size and roundness allow); and the image's soma ellipses (split, the default: one per hotspot, else one per outline). {pairs: [{id, end, by, widths, a, b, body, gap_um, angle_deg, confident, other}], bodies: [{cx, cy, a, b, angle_deg, ais}]}.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: A first guess for the Measure tool on the Process screen; it stores nothing. |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `sha` | path | string | yes |  | The file's sha-256, as POST /api/ais/files answered. |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `pixel_um` | number | yes |  | Microns per pixel, above 0. |
| `soma` | object | no |  | 0 <= min_um < max_um <= 200. |
| `soma.max_um` | number | no |  |  |
| `soma.min_um` | number | no |  |  |
| `soma.roundness` | number | no | 0 to 1 |  |
| `split` | boolean | no |  | One soma per hotspot. Default true. |
| `traces` | array of object | yes |  | At most 500. |
| `traces[].id` | any | yes |  | Yours, given back with its pair. |
| `traces[].pixels` | array of array of integer | yes |  | 1-based [x, y] whole numbers. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `bodies` | array of object | yes |  |  |
| `bodies[].a` | number | yes |  |  |
| `bodies[].ais` | any | yes |  | The id of the AIS it faces, or null. |
| `bodies[].angle_deg` | number | yes |  |  |
| `bodies[].b` | number | yes |  |  |
| `bodies[].cx` | number | yes |  |  |
| `bodies[].cy` | number | yes |  |  |
| `bodies[].z` | number | no |  | A Z-stack's: the soma's depth, in slice numbers. |
| `pairs` | array of object | yes |  |  |
| `pairs[].a` | array of number | yes |  |  |
| `pairs[].angle_deg` | number or null | yes |  |  |
| `pairs[].b` | array of number or null | yes |  |  |
| `pairs[].body` | integer or null | yes |  | Index into bodies. |
| `pairs[].by` | string | yes | one of `width`, `soma`, `default` |  |
| `pairs[].confident` | boolean | yes |  |  |
| `pairs[].end` | string | yes | one of `first`, `last` | The end at the soma. |
| `pairs[].gap_um` | number or null | yes |  |  |
| `pairs[].id` | any | yes |  |  |
| `pairs[].other` | object | yes |  | The same from the other end. |
| `pairs[].other.a` | array of number | yes |  |  |
| `pairs[].other.b` | array of number or null | yes |  |  |
| `pairs[].other.body` | integer or null | yes |  |  |
| `pairs[].other.end` | string | yes | one of `first`, `last` |  |
| `pairs[].other.gap_um` | number or null | yes |  |  |
| `pairs[].soma` | integer or null | yes |  | The same as body. |
| `pairs[].widths` | array of number or null | yes |  | [first, last] in um. |

### GET /api/ais/files/{sha}/processed.tif

A .czi's processed AIS channel as a TIFF (what tracing uses), for exports

A .czi's processed AIS channel as a TIFF (what tracing uses), for exports.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: File bytes: MCP messages are JSON, and clients cap their size. Fetch it over HTTP with the same key. |
| Errors | 400, 401, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `sha` | path | string | yes |  | The file's sha-256, as POST /api/ais/files answered. |

**Reply 200**: Success

Text, as `image/tiff`.

### GET /api/ais/files/{sha}/slice/{index}.png

One slice of a Z-stack, for the viewer's Z slider

One slice of a Z-stack, for the viewer's Z slider.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: Viewer images for the Process screen's z-stack slider; get_image gives an agent the processed view. |
| Errors | 400, 401, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `sha` | path | string | yes |  | The file's sha-256, as POST /api/ais/files answered. |
| `index` | path | integer | yes | at least 0 | 0-based. |

**Reply 200**: Success

Text, as `image/png`.

### GET /api/ais/files/{sha}/somata

A .czi's soma outlines

A .czi's soma outlines (soma.py), each its edge pixels as 1-based [x, y], for the Soma button; [] for a TIFF.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: Viewer overlay for the Process screen; detect_image and trace_click give an agent the results. |
| Errors | 400, 401, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `sha` | path | string | yes |  | The file's sha-256, as POST /api/ais/files answered. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `somata` | array of array of array of integer | yes |  | Per soma, its edge pixels as 1-based [x, y]. |

### GET /api/ais/files/{sha}/thumb.png

An image's thumbnail

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: Reached through get_image with kind thumb. |
| Errors | 400, 401, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `sha` | path | string | yes |  | The file's sha-256, as POST /api/ais/files answered. |

**Reply 200**: Success

Text, as `image/png`.

### GET /api/ais/files/{sha}/view.png

An image for the viewer

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`get_image`](mcp.md#get_image) |
| Errors | 400, 401, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `sha` | path | string | yes |  | The file's sha-256, as POST /api/ais/files answered. |

**Reply 200**: Success

Text, as `image/png`.

### GET /api/ais/folders

The Batches screen's folders

Every folder: id, name, parent_id (null at the top), position.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`list_folders`](mcp.md#list_folders) |
| Errors | 401, 429, 503 |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `folders` | array of object | yes |  |  |
| `folders[].created_at` | string | yes |  |  |
| `folders[].created_by` | integer | yes |  |  |
| `folders[].id` | integer | yes |  |  |
| `folders[].name` | string | yes |  |  |
| `folders[].parent_id` | integer or null | yes |  | null at the top. |
| `folders[].position` | integer | yes |  |  |
| `folders[].updated_at` | string | yes |  |  |

### POST /api/ais/folders

Create a folder

Body: {name, parent_id}: a new folder, first in its parent (null: the top) (admins).

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`create_folder`](mcp.md#create_folder) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `name` | string | yes |  |  |
| `parent_id` | integer or null | yes |  | null: the top. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `created_at` | string | yes |  |  |
| `created_by` | integer | yes |  |  |
| `id` | integer | yes |  |  |
| `name` | string | yes |  |  |
| `parent_id` | integer or null | yes |  | null at the top. |
| `position` | integer | yes |  |  |
| `updated_at` | string | yes |  |  |

### POST /api/ais/folders/order

Set the order of one folder's folders

Body: {parent_id, ids} (admins).

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`order_folders`](mcp.md#order_folders) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `ids` | array of integer | yes |  |  |
| `parent_id` | integer or null | yes |  | null: the top. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/ais/folders/{folder_id}/delete

Delete a folder

What was in it, folders and batches, moves up to its parent (admins).

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | None, HTTP only: Deleting a folder is kept out of agents' reach on purpose. |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `folder_id` | path | integer | yes | at least 1 |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |
| `trash_id` | integer | yes |  | Its entry in GET /api/ais/trash. |

### POST /api/ais/folders/{folder_id}/move

Move a folder into another

Body: {parent_id}: null for the top; not into itself or anything inside it (admins).

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`move_folder`](mcp.md#move_folder) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `folder_id` | path | integer | yes | at least 1 |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `parent_id` | integer or null | yes |  | null: the top. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `created_at` | string | yes |  |  |
| `created_by` | integer | yes |  |  |
| `id` | integer | yes |  |  |
| `name` | string | yes |  |  |
| `parent_id` | integer or null | yes |  | null at the top. |
| `position` | integer | yes |  |  |
| `updated_at` | string | yes |  |  |

### POST /api/ais/folders/{folder_id}/rename

Rename a folder

Body: {name} (admins).

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`rename_folder`](mcp.md#rename_folder) |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `folder_id` | path | integer | yes | at least 1 |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `name` | string | yes |  |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `created_at` | string | yes |  |  |
| `created_by` | integer | yes |  |  |
| `id` | integer | yes |  |  |
| `name` | string | yes |  |  |
| `parent_id` | integer or null | yes |  | null at the top. |
| `position` | integer | yes |  |  |
| `updated_at` | string | yes |  |  |

### POST /api/ais/local/channels

Find channel layouts in a folder on this computer

Body: {path}. The channel layouts of a folder's images, for the Add dialog to ask about before the server hashes anything.

|  |  |
|---|---|
| Who may call | browser session only, admins |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `path` | string | yes |  | An absolute path on this machine. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `layouts` | array of object | yes |  |  |
| `layouts[].colors` | array of string or null | yes |  | #rrggbb per channel, for a .czi; null for a TIFF. |
| `layouts[].count` | integer | yes |  | Files with this layout. |
| `layouts[].layout` | object | yes |  |  |
| `layouts[].layout.kind` | string | yes | one of `czi`, `tiff` |  |
| `layouts[].layout.names` | array of string | yes |  |  |
| `layouts[].roles` | array of object | yes |  |  |
| `layouts[].roles[].label` | string | yes |  |  |
| `layouts[].roles[].role` | string | yes | one of `ais`, `soma`, `other` |  |
| `layouts[].stacks` | integer | yes |  | How many of those files are Z-stack slices. |

### POST /api/ais/local/choose

Pick a folder on this computer

|  |  |
|---|---|
| Who may call | browser session only, admins |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `cancelled` | boolean | yes |  |  |
| `path` | string or null | yes |  | null when cancelled. |

### POST /api/ais/local/list

List a folder on this computer

|  |  |
|---|---|
| Who may call | browser session only, admins |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `path` | string | yes |  | An absolute path on this machine. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `dirs` | array of string | yes |  |  |
| `files` | array of object | yes |  | Its TIFFs. |
| `files[].name` | string | yes |  |  |
| `files[].size` | integer | yes |  | Bytes. |
| `parent` | string or null | yes |  | null at the top. |
| `path` | string | yes |  |  |

### POST /api/ais/local/matlab

Verify an image in MATLAB on this computer

Body: see matlab_run. Starts MATLAB's desktop on the original ais_auto.m for that image, on this machine (app/analysis/matlab.py).

|  |  |
|---|---|
| Who may call | browser session only, admins |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `cell` | string | yes |  | The cell's name as the browser shows it: a blinded name stays blind. |
| `clicks` | array of array of number | no |  | replay: one or two clicks as [x, y]. |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `mode` | string | no | one of `open`, `run`, `replay` | Default run. |
| `processed` | string | yes |  | The traced image's file id (its sha-256). |
| `raw` | string or null | no |  | The profile image's file id, when the cell has both. |
| `settings` | object or null | no |  | The method settings (app/analysis/ais_auto.Settings); missing ones are the original's. |
| `threshold` | number | no | 0 to 1 | Default 0.01. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `folder` | string | yes |  | Where the image was staged for MATLAB. |
| `matlab` | string | yes |  | The MATLAB that was started. |
| `ok` | boolean | yes |  |  |

### POST /api/ais/local/open

Open a file on this computer

|  |  |
|---|---|
| Who may call | browser session only, admins |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `path` | string | yes |  | An absolute path on this machine. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/ais/local/reveal

Show a file in Finder

|  |  |
|---|---|
| Who may call | browser session only, admins |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `path` | string | yes |  | An absolute path on this machine. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/ais/local/stacks

Find Z-stacks in a folder on this computer

Body: {path}. The Z-stacks under a folder, by name, for the Add dialog to ask about before the server hashes anything.

|  |  |
|---|---|
| Who may call | browser session only, admins |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `path` | string | yes |  | An absolute path on this machine. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `stacks` | array of object | yes |  |  |
| `stacks[].cell` | string | yes |  |  |
| `stacks[].slices` | integer | yes |  |  |

### GET /api/ais/local/status

Whether folders on this computer and MATLAB are available

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: Whether Open path and MATLAB work on this machine: those routes need a browser session. |
| Errors | 401, 429, 503 |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes |  | Open path works for you: an admin with a browser session, on a server that allows it. |
| `helper` | boolean | yes |  | Your MATLAB helper has polled lately. |
| `helper_enabled` | boolean | yes |  | The MATLAB helper is switched on. |
| `matlab` | boolean | yes |  | MATLAB can open on this machine and you are sitting at it. |
| `platform` | string | yes | one of `mac`, `windows`, `linux` | The server's. |

### POST /api/ais/matlab/bundle

Download a MATLAB replay zip

Body: see matlab_run. The zip "Download MATLAB Replay" saves: the same images /file and /processed.tif already give a signed-in person, so this needs nothing more than that.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: A MATLAB run as a zip download for a person's computer. |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `cell` | string | yes |  | The cell's name as the browser shows it: a blinded name stays blind. |
| `clicks` | array of array of number | no |  | replay: one or two clicks as [x, y]. |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `mode` | string | no | one of `open`, `run`, `replay` | Default run. |
| `processed` | string | yes |  | The traced image's file id (its sha-256). |
| `raw` | string or null | no |  | The profile image's file id, when the cell has both. |
| `settings` | object or null | no |  | The method settings (app/analysis/ais_auto.Settings); missing ones are the original's. |
| `threshold` | number | no | 0 to 1 | Default 0.01. |

**Reply 200**: Success

Text, as `application/zip`.

### GET /api/ais/matlab/helper/download/{platform}

The helper for one OS and CPU, from helper/build.sh

The helper for one OS and CPU, from helper/build.sh.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: The MATLAB helper program itself, a download for a person's computer. |
| Errors | 400, 401, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `platform` | path | string | yes | one of `darwin-arm64`, `darwin-x86_64`, `darwin-amd64`, `linux-x86_64`, `linux-amd64`, `linux-aarch64`, `linux-arm64`, `windows-amd64` | `uname -s`-`uname -m`, lowercased, or Go's name for it. |

**Reply 200**: Success

Raw bytes, as `application/octet-stream`.

### GET /api/ais/matlab/helper/jobs/{job_id}/bundle

The claimed run's zip, built now rather than held in memory waiting

The claimed run's zip, built now rather than held in memory waiting.

|  |  |
|---|---|
| Who may call | API key only, anyone signed in |
| MCP tool | None, HTTP only: Called by the MATLAB helper program, not by agents; the bundle is a zip. |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `job_id` | path | string | yes |  |  |

**Reply 200**: Success

Text, as `application/zip`.

### POST /api/ais/matlab/helper/jobs/{job_id}/done

Report what the helper launched

Body: {ok, message?}: what the helper did with the job.

|  |  |
|---|---|
| Who may call | API key only, anyone signed in |
| MCP tool | None, HTTP only: Called by the MATLAB helper program, not by agents. |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `job_id` | path | string | yes |  |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `message` | string | no |  | Why not, shown to the person. Cut to 500 characters. |
| `ok` | boolean | yes |  | Whether MATLAB started. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/ais/matlab/helper/key

Make a MATLAB helper key

The Connect button: a key good for the helper's routes and nothing else (app/models/api_keys.py). The credential appears here and nowhere else.

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 400, 401, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 201**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `credential` | string | yes |  | The helper's key, sent as Authorization: Bearer. Shown only here: treat it like a password. |

### GET /api/ais/matlab/helper/next

The helper's next run

Polled by the helper: also how the server knows it is there.

|  |  |
|---|---|
| Who may call | API key only, anyone signed in |
| MCP tool | None, HTTP only: Called by the MATLAB helper program, not by agents. |
| Errors | 401, 403, 404, 429, 503 |

**Reply 200**: The run to open, now claimed. 204 with no body when there is none.

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `cell` | string | yes |  | The cell's name, safe as a file name. |
| `id` | string | yes |  | The job's id, for its bundle and done routes. |
| `mode` | string | yes | one of `open`, `run`, `replay` |  |

### POST /api/ais/matlab/send

Send a MATLAB run to your helper

Body: see matlab_run. Hands the run to the caller's own helper and answers with what became of it.

|  |  |
|---|---|
| Who may call | browser session only, anyone signed in |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `cell` | string | yes |  | The cell's name as the browser shows it: a blinded name stays blind. |
| `clicks` | array of array of number | no |  | replay: one or two clicks as [x, y]. |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `mode` | string | no | one of `open`, `run`, `replay` | Default run. |
| `processed` | string | yes |  | The traced image's file id (its sha-256). |
| `raw` | string or null | no |  | The profile image's file id, when the cell has both. |
| `settings` | object or null | no |  | The method settings (app/analysis/ais_auto.Settings); missing ones are the original's. |
| `threshold` | number | no | 0 to 1 | Default 0.01. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### GET /api/ais/measure-types

The team's measurement types for the Measure tool's Type picker

The team's measurement types for the Measure tool's Type picker.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`list_measure_types`](mcp.md#list_measure_types) |
| Errors | 401, 429, 503 |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `types` | array of string | yes |  |  |

### POST /api/ais/measure-types

Set the measurement types

Body: {types: [name, ...]}: the team's new list (admins).

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`set_measure_types`](mcp.md#set_measure_types) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `types` | array of string | yes |  | 1 to 50 names, up to 100 characters each, in order. Repeats are dropped. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `types` | array of string | yes |  | The list as saved. |

### GET /api/ais/measurements

Recorded measurements

?batch=<id> for one batch, anything else for all.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`list_measurements`](mcp.md#list_measurements) |
| Errors | 400, 401, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch` | query | string | no |  | A batch id; anything else lists every batch's. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `measurements` | array of [`Measurement`](#measurement) | yes |  | Oldest first. |

### POST /api/ais/measurements

Record a measurement

Body: {batch_id, image, measurement}: a line recorded on an image.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`add_measurement`](mcp.md#add_measurement) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `batch_id` | integer | yes |  |  |
| `client_id` | string | no |  | Your own id for it (8-64 letters, digits, dashes): sent again, it answers with the line already made. |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `image` | string | yes |  | The image's key in the batch. |
| `measurement` | object | yes |  | Every number 0 or more. |
| `measurement.a_x` | number | yes |  |  |
| `measurement.a_y` | number | yes |  |  |
| `measurement.b_x` | number | yes |  |  |
| `measurement.b_y` | number | yes |  |  |
| `measurement.label` | string | no |  |  |
| `measurement.length_px` | number | yes |  |  |
| `measurement.length_um` | number | yes |  |  |
| `measurement.pixconv` | number | yes |  |  |
| `measurement.type` | string | no |  | One of the team's measurement types, or empty. |

**Reply 200**: Success

[`Measurement`](#measurement).

### POST /api/ais/measurements/{measurement_id}/delete

Delete a measurement

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`delete_measurement`](mcp.md#delete_measurement) |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `measurement_id` | path | integer | yes |  |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `expect` | integer | no | at least 0 | The rev you last saw. Answers 409, with the record as it is now, if it has moved on. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |
| `renumbered` | array of object | yes |  | The image's other lines whose number changed, with their new n. |
| `renumbered[].id` | integer | yes |  |  |
| `renumbered[].n` | integer | yes |  |  |

### POST /api/ais/measurements/{measurement_id}/update

Change a measurement

Body: {measurement}: a recorded line's new ends, length and label.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`update_measurement`](mcp.md#update_measurement) |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `measurement_id` | path | integer | yes |  |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `expect` | integer | no | at least 0 | The rev you last saw. Answers 409, with the record as it is now, if it has moved on. |
| `measurement` | object | yes |  |  |
| `measurement.a_x` | number | yes |  |  |
| `measurement.a_y` | number | yes |  |  |
| `measurement.b_x` | number | yes |  |  |
| `measurement.b_y` | number | yes |  |  |
| `measurement.label` | string | no |  |  |
| `measurement.length_px` | number | yes |  |  |
| `measurement.length_um` | number | yes |  |  |
| `measurement.pixconv` | number | yes |  |  |
| `measurement.type` | string | no |  | One of the team's measurement types, or empty. |

**Reply 200**: Success

[`Measurement`](#measurement).

### GET /api/ais/report

The batch report as JSON

The Batches screen's report (report.xlsx) as JSON sheets, each {columns, rows}: summary, images, assignees, ais, measurements, measurement_types, and for admins original_names, by_treatment and statistics. Images left out are not in it unless everything=1; unblind=1 (admins only) puts blinded images under their original names. See app/analysis/report.py.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`export_report`](mcp.md#export_report) |
| Errors | 400, 401, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch` | query | string | no |  | all (default), a batch id, or ids separated by commas |
| `everything` | query | string | no | one of `0`, `1`, `false`, `true` | 0 or 1: also the images left out |
| `unblind` | query | string | no | one of `0`, `1`, `false`, `true` | 0 or 1 (admins): original names |
| `sheets` | query | string | no |  | sheet names separated by commas: only those |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `batches` | array of object | yes |  |  |
| `batches[].id` | integer | yes |  |  |
| `batches[].name` | string | yes |  |  |
| `everything` | boolean | yes |  |  |
| `sheets` | map of object | yes |  | By name: summary, images, assignees, ais, measurements, measurement_types, and for admins original_names, by_treatment and statistics once images have treatments. |
| `unblinded` | boolean | yes |  | Whether blinded images are under their original names. |

### GET /api/ais/results

Accepted AIS

?batch=<id> for one batch, anything else for all.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`list_results`](mcp.md#list_results) |
| Errors | 400, 401, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `batch` | query | string | no |  | A batch id; anything else lists every batch's. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `results` | array of [`AISResult`](#aisresult) | yes |  | Oldest first. |

### POST /api/ais/results

Accept an AIS

Body: {batch_id, image, row} with row the accepted trace's numbers.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`save_result`](mcp.md#save_result) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `batch_id` | integer | yes |  |  |
| `client_id` | string | no |  | Your own id for it (8-64 letters, digits, dashes): sent again, it answers with the AIS already made. |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `image` | string | yes |  | The image's key in the batch. |
| `row` | object | yes |  | The accepted trace's numbers, texts and pixels, as POST /api/ais/trace gives them. |

**Reply 200**: Success

[`AISResult`](#aisresult).

### POST /api/ais/results/import

Import results

Body: {name, rows}: results kept in a browser before they lived here.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: A results file upload: MCP messages are JSON, and clients cap their size. Send it over HTTP with the same key. |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `name` | string | no |  | The new batch's name. Default Imported from browser. |
| `rows` | array of object | yes |  | 1 to 5000 accepted rows, each with its image (the cell) and optionally its sha. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `batch_id` | integer | yes |  | The new batch they went into. |

### POST /api/ais/results/{result_id}/delete

Delete an accepted AIS

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`delete_result`](mcp.md#delete_result) |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `result_id` | path | integer | yes |  |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `expect` | integer | no | at least 0 | The rev you last saw. Answers 409, with the record as it is now, if it has moved on. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |
| `renumbered` | array of object | yes |  | The image's other AIS whose number changed, with their new n. |
| `renumbered[].id` | integer | yes |  |  |
| `renumbered[].n` | integer | yes |  |  |

### POST /api/ais/results/{result_id}/soma

Set an accepted AIS's soma

Body: {soma}: an accepted AIS's distance to its soma (the Measure tool), or null to clear it. The trace is left as it is.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`set_result_soma`](mcp.md#set_result_soma) |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `result_id` | path | integer | yes |  |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `expect` | integer | no | at least 0 | The rev you last saw. Answers 409, with the record as it is now, if it has moved on. |
| `soma` | object or null | yes |  |  |
| `soma.soma_ais_x` | number | yes |  |  |
| `soma.soma_ais_y` | number | yes |  |  |
| `soma.soma_dz_um` | number | no |  | Z-stacks: the distance in depth. |
| `soma.soma_px` | number | yes |  |  |
| `soma.soma_um` | number | yes |  |  |
| `soma.soma_x` | number | yes |  |  |
| `soma.soma_xy_um` | number | no |  | Z-stacks: the distance across the image. |
| `soma.soma_y` | number | yes |  |  |

**Reply 200**: Success

[`AISResult`](#aisresult).

### POST /api/ais/results/{result_id}/update

Change an accepted AIS

Body: {row}: an accepted AIS traced again (the Edit tool). It keeps its number and origin.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`update_result`](mcp.md#update_result) |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `result_id` | path | integer | yes |  |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `expect` | integer | no | at least 0 | The rev you last saw. Answers 409, with the record as it is now, if it has moved on. |
| `row` | object | yes |  | The new trace's numbers, texts and pixels, as POST /api/ais/trace gives them. |

**Reply 200**: Success

[`AISResult`](#aisresult).

### POST /api/ais/trace

Trace an AIS from a click (ais_auto.m)

Body: {processed, raw?, click: [x, y], click2?: [x, y], threshold?, settings?: {smooth, kernel, sigma, ...}, engine?: "fast"}. Clicks are MATLAB axes coordinates (x = column, y = row, pixel centres at 1..n). click2 stands in for the second ginput after re-thresholding; by default the first click is used again. threshold defaults to 0.01, what the original was called with (0 means Otsu, as in the original). engine "fast" is Settings' Method "ais_auto.m (fast)": the same answer, sooner.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`trace_click`](mcp.md#trace_click) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `click` | array of number | yes |  | [x, y]. |
| `click2` | array of number or null | no |  | [x, y]. |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `engine` | string | no | one of `fast` |  |
| `processed` | string | yes |  | The traced image's sha. |
| `raw` | string or null | no |  | The raw image's sha, for a TIFF pair. |
| `settings` | object | no |  | The method's settings; missing ones are the original's. |
| `threshold` | number | no | 0 to 1 | Default 0.01; 0 is Otsu. |
| `z_method` | string | no |  | On a Z-stack: how its 3D length is measured. |

**Reply 200**: ais_auto.m's answer: ok, pixels, measures, shape, notes, and z on a Z-stack.

An empty object.

### GET /api/ais/trash

The Batches screen's trash

What deleting a batch or folder, or resetting a batch, took away in the last 30 days, newest first: {entries: [{id, kind (batch | folder | reset), name, deleted_at, deleted_by, deleted_by_name, expires_at, can_restore, counts}], days}.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: The trash only holds what the Batches screen deleted, which agents cannot do. |
| Errors | 401, 429, 503 |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `days` | integer | yes |  | How long an entry is kept. |
| `entries` | array of object | yes |  | Newest first. |
| `entries[].batch_id` | integer | no |  | A batch or reset. |
| `entries[].batches` | integer | no |  | A folder: the batches it held. |
| `entries[].can_restore` | boolean | yes |  | Whether you may put it back. |
| `entries[].deleted_at` | string | yes |  |  |
| `entries[].deleted_by` | integer or null | yes |  |  |
| `entries[].deleted_by_name` | string | yes |  |  |
| `entries[].expires_at` | string | yes |  |  |
| `entries[].folders` | integer | no |  | A folder: the folders it held. |
| `entries[].id` | integer | yes |  |  |
| `entries[].images` | integer | no |  | A batch. |
| `entries[].kind` | string | yes | one of `batch`, `folder`, `reset` |  |
| `entries[].measurements` | integer | no |  | A batch or reset: the recorded lines. |
| `entries[].name` | string | yes |  |  |
| `entries[].results` | integer | no |  | A batch or reset: the AIS. |
| `entries[].scope` | string | no | one of `all`, `auto` | A reset. |

### POST /api/ais/trash/{trash_id}/purge

Delete from the trash for good

The entry gone for good (admins).

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | None, HTTP only: Deleting for good is kept out of agents' reach on purpose. |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `trash_id` | path | integer | yes | at least 1 |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/ais/trash/{trash_id}/restore

Restore from the trash

Put a deleted batch (with its AIS and lines), folder or reset back. A batch: whoever deleted it or an admin; a folder or reset: admins.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: The trash only holds what the Batches screen deleted, which agents cannot do. |
| Errors | 400, 401, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `trash_id` | path | integer | yes | at least 1 |  |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `batch_id` | integer | no |  | A batch or reset. |
| `batches` | integer | no |  | A folder: the batches it held. |
| `deleted_at` | string | yes |  |  |
| `deleted_by` | integer or null | yes |  |  |
| `expires_at` | string | yes |  |  |
| `folders` | integer | no |  | A folder: the folders it held. |
| `id` | integer | yes |  |  |
| `images` | integer | no |  | A batch. |
| `kind` | string | yes | one of `batch`, `folder`, `reset` |  |
| `measurements` | integer | no |  | A batch or reset: the recorded lines. |
| `name` | string | yes |  |  |
| `results` | integer | no |  | A batch or reset: the AIS. |
| `scope` | string | no | one of `all`, `auto` | A reset. |

### POST /api/bulk/ais/batches/archive

Archive or unarchive a batch, for many at once

Runs POST /api/ais/batches/{batch_id}/archive once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`archive_batch_bulk`](mcp.md#archive_batch_bulk) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].archived` | boolean | no |  |  |
| `items[].batch_id` | integer | yes | at least 1 |  |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |
| `shared.archived` | boolean | no |  |  |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

### POST /api/bulk/ais/batches/assign

Split a batch among people, for many at once

Runs POST /api/ais/batches/{batch_id}/assign once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | [`assign_batch_bulk`](mcp.md#assign_batch_bulk) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].batch_id` | integer | yes | at least 1 |  |
| `items[].shares` | array of object | no |  |  |
| `items[].shares[].percent` | number | yes |  | Above 0; the shares are scaled to sum 100. |
| `items[].shares[].user_id` | integer | yes |  |  |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |
| `shared.shares` | array of object | no |  |  |
| `shared.shares[].percent` | number | yes |  | Above 0; the shares are scaled to sum 100. |
| `shared.shares[].user_id` | integer | yes |  |  |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

### POST /api/bulk/ais/batches/delete

Delete a batch, for many at once

Runs POST /api/ais/batches/{batch_id}/delete once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: Deleting a whole batch is kept out of agents' reach on purpose. |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].batch_id` | integer | yes | at least 1 |  |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

### POST /api/bulk/ais/batches/done

Mark an image done or not done, for many at once

Runs POST /api/ais/batches/{batch_id}/done once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`set_image_done_bulk`](mcp.md#set_image_done_bulk) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].batch_id` | integer | yes | at least 1 |  |
| `items[].done` | boolean | no |  |  |
| `items[].image` | string | no |  | The image's key. |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |
| `shared.done` | boolean | no |  |  |
| `shared.image` | string | no |  | The image's key. |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

### POST /api/bulk/ais/batches/reset

Reset a batch's results, for many at once

Runs POST /api/ais/batches/{batch_id}/reset once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | None, HTTP only: Resetting many batches at once, all results included, is kept out of agents' reach on purpose. |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].batch_id` | integer | yes | at least 1 |  |
| `items[].scope` | string | no | one of `all`, `auto` |  |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |
| `shared.scope` | string | no | one of `all`, `auto` |  |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

### POST /api/bulk/ais/measurements/delete

Delete a measurement, for many at once

Runs POST /api/ais/measurements/{measurement_id}/delete once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`delete_measurement_bulk`](mcp.md#delete_measurement_bulk) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].expect` | integer | no | at least 0 | The rev you last saw. Answers 409, with the record as it is now, if it has moved on. |
| `items[].measurement_id` | integer | yes |  |  |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |
| `shared.expect` | integer | no | at least 0 | The rev you last saw. Answers 409, with the record as it is now, if it has moved on. |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

### POST /api/bulk/ais/measurements/update

Change a measurement, for many at once

Runs POST /api/ais/measurements/{measurement_id}/update once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`update_measurement_bulk`](mcp.md#update_measurement_bulk) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].expect` | integer | no | at least 0 | The rev you last saw. Answers 409, with the record as it is now, if it has moved on. |
| `items[].measurement` | object | no |  |  |
| `items[].measurement.a_x` | number | yes |  |  |
| `items[].measurement.a_y` | number | yes |  |  |
| `items[].measurement.b_x` | number | yes |  |  |
| `items[].measurement.b_y` | number | yes |  |  |
| `items[].measurement.label` | string | no |  |  |
| `items[].measurement.length_px` | number | yes |  |  |
| `items[].measurement.length_um` | number | yes |  |  |
| `items[].measurement.pixconv` | number | yes |  |  |
| `items[].measurement.type` | string | no |  | One of the team's measurement types, or empty. |
| `items[].measurement_id` | integer | yes |  |  |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |
| `shared.expect` | integer | no | at least 0 | The rev you last saw. Answers 409, with the record as it is now, if it has moved on. |
| `shared.measurement` | object | no |  |  |
| `shared.measurement.a_x` | number | yes |  |  |
| `shared.measurement.a_y` | number | yes |  |  |
| `shared.measurement.b_x` | number | yes |  |  |
| `shared.measurement.b_y` | number | yes |  |  |
| `shared.measurement.label` | string | no |  |  |
| `shared.measurement.length_px` | number | yes |  |  |
| `shared.measurement.length_um` | number | yes |  |  |
| `shared.measurement.pixconv` | number | yes |  |  |
| `shared.measurement.type` | string | no |  | One of the team's measurement types, or empty. |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

### POST /api/bulk/ais/results/delete

Delete an accepted AIS, for many at once

Runs POST /api/ais/results/{result_id}/delete once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`delete_result_bulk`](mcp.md#delete_result_bulk) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].expect` | integer | no | at least 0 | The rev you last saw. Answers 409, with the record as it is now, if it has moved on. |
| `items[].result_id` | integer | yes |  |  |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |
| `shared.expect` | integer | no | at least 0 | The rev you last saw. Answers 409, with the record as it is now, if it has moved on. |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

### POST /api/bulk/ais/results/update

Change an accepted AIS, for many at once

Runs POST /api/ais/results/{result_id}/update once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | [`update_result_bulk`](mcp.md#update_result_bulk) |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].expect` | integer | no | at least 0 | The rev you last saw. Answers 409, with the record as it is now, if it has moved on. |
| `items[].result_id` | integer | yes |  |  |
| `items[].row` | object | no |  | The new trace's numbers, texts and pixels, as POST /api/ais/trace gives them. |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |
| `shared.expect` | integer | no | at least 0 | The rev you last saw. Answers 409, with the record as it is now, if it has moved on. |
| `shared.row` | object | no |  | The new trace's numbers, texts and pixels, as POST /api/ais/trace gives them. |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

### POST /api/bulk/ais/trash/purge

Delete from the trash for good, for many at once

Runs POST /api/ais/trash/{trash_id}/purge once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | None, HTTP only: Deleting for good is kept out of agents' reach on purpose. |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].trash_id` | integer | yes | at least 1 |  |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

### POST /api/bulk/ais/trash/restore

Restore from the trash, for many at once

Runs POST /api/ais/trash/{trash_id}/restore once per item: items holds each one's id and fields, shared the fields they have in common (an item's own win). Each runs as that route would, in order, and one failing does not stop the rest; the reply says how each went. At most 100 items.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: The trash only holds what the Batches screen deleted, which agents cannot do. |
| Errors | 400, 401, 403, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `items` | array of object | yes |  | One entry per thing to change: its id, and any field that differs from shared. |
| `items[].trash_id` | integer | yes | at least 1 |  |
| `shared` | object | no |  | Fields every item gets, unless the item sets its own. |

**Reply 200**: Success

[`BulkReply`](#bulkreply).

## About

| Method | Path | Summary | Who may call |
|---|---|---|---|
| GET | [`/api/about/report`](#get-apiaboutreport) | The ais_auto.m report, as Markdown | browser session or API key, anyone signed in |

### GET /api/about/report

The ais_auto.m report, as Markdown

docs/ais_auto_report.md as {"markdown": ...}, for the About screen. Read on every call so an edited report shows without a restart.

|  |  |
|---|---|
| Who may call | browser session or API key, anyone signed in |
| MCP tool | None, HTTP only: The About screen's copy of a document in the repository; nothing to act on. |
| Errors | 401, 404, 429, 503 |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `markdown` | string | yes |  | docs/ais_auto_report.md as it is on disk. |

## Instances

| Method | Path | Summary | Who may call |
|---|---|---|---|
| POST | [`/api/owner/control`](#post-apiownercontrol) | Go back to the Instances screen | browser session only, the owner |
| GET | [`/api/owner/instances`](#get-apiownerinstances) | Every instance | browser session or API key, admins |
| POST | [`/api/owner/instances`](#post-apiownerinstances) | Create an instance | browser session or API key, admins |
| POST | [`/api/owner/instances/legacy-credentials/end`](#post-apiownerinstanceslegacy-credentialsend) | Stop credentials from before instances working | browser session only, the owner |
| GET | [`/api/owner/instances/{iid}/accounts`](#get-apiownerinstancesiidaccounts) | An instance's accounts | browser session only, the owner |
| POST | [`/api/owner/instances/{iid}/admins`](#post-apiownerinstancesiidadmins) | Appoint or remove an instance admin | browser session or API key, admins |
| POST | [`/api/owner/instances/{iid}/archive`](#post-apiownerinstancesiidarchive) | Archive an instance | browser session only, the owner |
| POST | [`/api/owner/instances/{iid}/auth-overrides`](#post-apiownerinstancesiidauth-overrides) | Tighten sign-in for one instance | browser session only, the owner |
| POST | [`/api/owner/instances/{iid}/enter`](#post-apiownerinstancesiidenter) | Go into an instance as its owner | browser session only, the owner |
| POST | [`/api/owner/instances/{iid}/export`](#post-apiownerinstancesiidexport) | Download one instance | browser session only, the owner |
| POST | [`/api/owner/instances/{iid}/limits`](#post-apiownerinstancesiidlimits) | Set an instance's limits | browser session only, the owner |
| POST | [`/api/owner/instances/{iid}/rename`](#post-apiownerinstancesiidrename) | Rename an instance | browser session or API key, admins |
| POST | [`/api/owner/instances/{iid}/restore`](#post-apiownerinstancesiidrestore) | Bring an archived instance back | browser session only, the owner |
| GET | [`/api/owner/storage`](#get-apiownerstorage) | The disk, and each instance's share | browser session only, the owner |

### POST /api/owner/control

Go back to the Instances screen

|  |  |
|---|---|
| Who may call | browser session only, the owner |
| Errors | 400, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `expires_at` | string (date-time) or null | yes |  | null when it never expires. |
| `expires_in_seconds` | integer | yes |  | 0 when it never expires. |
| `login_path` | string | yes |  | Path of the login link. A credential: treat it like a password. |
| `login_url` | string | no |  | The same link as a full address, on server.public_url (or a guess from the listen address). A credential: treat it like a password. Empty from the portal-only owner link. |
| `max_uses` | integer | yes |  | 0 when unlimited. |
| `unlimited` | boolean | yes |  |  |

### GET /api/owner/instances

Every instance

Every instance, for the owner's session in control, or a service account's admin key in control (ProjectPortal's).

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | None, HTTP only: For ProjectPortal's control key, which calls the HTTP API; an MCP connection works inside one instance. |
| Errors | 401, 403, 404, 429, 503 |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `instances` | array of [`Instance`](#instance) | yes |  |  |
| `legacy_credentials` | boolean | yes |  | Links, keys and browsers from before instances still work in the instance they were moved into. |
| `legacy_instance` | string | no |  | The instance they work in. |
| `legacy_used_30d` | integer or null | no |  | How many of them were used in the last 30 days: sessions, keys and links, each counted once. Only while they still work. |

### POST /api/owner/instances

Create an instance

Makes an instance and its first instance admin, and answers that admin's one-use login link. For the owner's session in control, or a service account's admin key in control (ProjectPortal's); a key also gets portal_key, an admin key for a service account of the same name inside the new instance, lasting as long as the calling key.

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | None, HTTP only: For ProjectPortal's control key, which calls the HTTP API; an MCP connection works inside one instance. |
| Errors | 400, 401, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `admin_name` | string | no | at most 80 characters | Name of its first instance admin. Defaults to Instance admin. |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `name` | string | yes | 1 to 80 characters | The instance's name. Only the owner sees it. |

**Reply 201**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `admin_user_id` | integer | yes |  |  |
| `expires_at` | string (date-time) or null | yes |  | null when it never expires. |
| `expires_in_seconds` | integer | yes |  | 0 when it never expires. |
| `iid` | string | yes |  |  |
| `login_path` | string | yes |  | Path of the login link. A credential: treat it like a password. |
| `login_url` | string | no |  | The same link as a full address, on server.public_url (or a guess from the listen address). A credential: treat it like a password. Empty from the portal-only owner link. |
| `max_uses` | integer | yes |  | 0 when unlimited. |
| `portal_key` | [`NewAPIKey`](#newapikey) or null | no |  | Only when a control key made the instance: an admin key, shown only now, for a service account of the same name inside it. |
| `unlimited` | boolean | yes |  |  |

### POST /api/owner/instances/legacy-credentials/end

Stop credentials from before instances working

|  |  |
|---|---|
| Who may call | browser session only, the owner |
| Errors | 400, 403, 404, 429, 503 |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### GET /api/owner/instances/{iid}/accounts

An instance's accounts

|  |  |
|---|---|
| Who may call | browser session only, the owner |
| Errors | 400, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `iid` | path | string | yes |  | The instance's id. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `users` | array of [`User`](#user) | yes |  |  |

### POST /api/owner/instances/{iid}/admins

Appoint or remove an instance admin

Makes an account of an instance its instance admin (on: true), or an admin again (on: false). For the owner's session in control, or a service account's admin key in control (ProjectPortal's).

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | None, HTTP only: For ProjectPortal's control key, which calls the HTTP API; an MCP connection works inside one instance. |
| Errors | 400, 401, 403, 404, 409, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `iid` | path | string | yes |  | The instance's id. |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `on` | boolean | yes |  | true makes the account an instance admin; false makes it an admin. |
| `user_id` | integer | yes | at least 1 |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/owner/instances/{iid}/archive

Archive an instance

|  |  |
|---|---|
| Who may call | browser session only, the owner |
| Errors | 400, 403, 404, 410, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `iid` | path | string | yes |  | The instance's id. |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/owner/instances/{iid}/auth-overrides

Tighten sign-in for one instance

|  |  |
|---|---|
| Who may call | browser session only, the owner |
| Errors | 400, 403, 404, 410, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `iid` | path | string | yes |  | The instance's id. |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `api_keys_off` | boolean | no |  |  |
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `invite_links_off` | boolean | no |  |  |
| `passwords_off` | boolean | no |  |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/owner/instances/{iid}/enter

Go into an instance as its owner

|  |  |
|---|---|
| Who may call | browser session only, the owner |
| Errors | 400, 403, 404, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `iid` | path | string | yes |  | The instance's id. |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `expires_at` | string (date-time) or null | yes |  | null when it never expires. |
| `expires_in_seconds` | integer | yes |  | 0 when it never expires. |
| `login_path` | string | yes |  | Path of the login link. A credential: treat it like a password. |
| `login_url` | string | no |  | The same link as a full address, on server.public_url (or a guess from the listen address). A credential: treat it like a password. Empty from the portal-only owner link. |
| `max_uses` | integer | yes |  | 0 when unlimited. |
| `unlimited` | boolean | yes |  |  |

### POST /api/owner/instances/{iid}/export

Download one instance

|  |  |
|---|---|
| Who may call | browser session only, the owner |
| Errors | 400, 403, 404, 410, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `iid` | path | string | yes |  | The instance's id. |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `include_key` | boolean | no |  | Put the instance's own key in the file, so it opens without this container. Never secret.key. |

**Reply 200**: Success

Text, as `application/gzip`.

### POST /api/owner/instances/{iid}/limits

Set an instance's limits

|  |  |
|---|---|
| Who may call | browser session only, the owner |
| Errors | 400, 403, 404, 410, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `iid` | path | string | yes |  | The instance's id. |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `max_accounts` | integer | yes | at least 0 | Accounts allowed. 0 uses the server's default. |
| `requests_per_minute` | integer | yes | at least 0 | Requests per minute. 0 uses the server's default. |
| `storage_bytes` | integer | yes | at least 0 | File bytes allowed. 0 uses the server's default. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/owner/instances/{iid}/rename

Rename an instance

Renames an instance. For the owner's session in control, or a service account's admin key in control (ProjectPortal's).

|  |  |
|---|---|
| Who may call | browser session or API key, admins |
| MCP tool | None, HTTP only: For ProjectPortal's control key, which calls the HTTP API; an MCP connection works inside one instance. |
| Errors | 400, 401, 403, 404, 410, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `iid` | path | string | yes |  | The instance's id. |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |
| `name` | string | yes | 1 to 80 characters |  |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### POST /api/owner/instances/{iid}/restore

Bring an archived instance back

|  |  |
|---|---|
| Who may call | browser session only, the owner |
| Errors | 400, 403, 404, 409, 410, 429, 503 |

**Parameters**

| Name | In | Type | Required | Limits | Description |
|---|---|---|---|---|---|
| `iid` | path | string | yes |  | The instance's id. |

**Request body**

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `csrf_token` | string | no |  | From GET /api/me. Browser sessions only. |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

### GET /api/owner/storage

The disk, and each instance's share

|  |  |
|---|---|
| Who may call | browser session only, the owner |
| Errors | 404, 429, 503 |

**Reply 200**: Success

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `disk_free_bytes` | integer | no |  | Left out where the system will not say. |
| `disk_total_bytes` | integer | no |  | Left out where the system will not say. |
| `instances` | array of object | yes |  |  |
| `instances[].bytes` | integer | yes |  | Everything in the instance's folder: database, files and log. |
| `instances[].iid` | string | yes |  |  |

## Schemas

The shapes the routes above refer to by name.

### AISResult

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `accepted_at` | string (date-time) | yes |  |  |
| `arc_um` | number or null | yes |  |  |
| `area_blob_um2` | number or null | no |  | Missing on AIS accepted before area was measured. |
| `area_width_um2` | number or null | no |  |  |
| `auto_max_branchiness` | number | no |  |  |
| `auto_max_soma_gap` | number | no |  |  |
| `auto_method` | string | no |  |  |
| `auto_min_brightness` | number | no |  |  |
| `auto_min_contrast` | number | no |  |  |
| `auto_min_length` | number | no |  |  |
| `auto_min_length_shown` | number | no |  |  |
| `auto_min_score` | number | no |  |  |
| `auto_min_width` | number | no |  |  |
| `auto_review` | string | no |  |  |
| `auto_start` | string | no |  |  |
| `batch_id` | integer | yes |  |  |
| `batch_name` | string | yes |  |  |
| `brightness` | number or null | no |  |  |
| `cell` | string | yes |  |  |
| `click2_x` | number or null | yes |  |  |
| `click2_y` | number or null | yes |  |  |
| `click_x` | number or null | yes |  |  |
| `click_y` | number or null | yes |  |  |
| `client_id` | string | no |  | The browser's own id for it, when it sent one. |
| `created_by` | integer | yes |  | Who accepted it. |
| `edited_at` | string (date-time) | no |  |  |
| `edited_by` | integer | no |  |  |
| `end_um` | number or null | yes |  |  |
| `f` | number or null | yes |  |  |
| `file` | string | yes |  |  |
| `id` | integer | yes |  |  |
| `image` | string | yes |  | The image's key in its batch. |
| `kernel` | number or null | yes |  |  |
| `length_3d_um` | number | no |  |  |
| `length_str` | string | yes |  |  |
| `length_um` | number or null | yes |  |  |
| `length_xy_um` | number | no |  |  |
| `max_passes` | number or null | yes |  |  |
| `max_path` | number or null | yes |  |  |
| `max_um` | number or null | yes |  |  |
| `mid_um` | number or null | yes |  |  |
| `min_pixels` | number or null | yes |  |  |
| `n` | integer | yes |  | Its number on the image, 1..k. |
| `notes` | string | yes |  |  |
| `origin` | string | yes |  | auto for one auto mode found, empty for a click. |
| `pixconv` | number or null | yes |  |  |
| `pixels` | array of array of integer | yes |  | The trace, as [x, y] pairs. |
| `profile_points` | number or null | yes |  |  |
| `rev` | integer | no |  | Bumped by each change; missing until the first. |
| `sha` | string | yes |  |  |
| `sigma` | number or null | yes |  |  |
| `smooth` | string | yes |  |  |
| `soma_ais_x` | number or null | no |  |  |
| `soma_ais_y` | number or null | no |  |  |
| `soma_at` | string (date-time) or null | no |  |  |
| `soma_by` | integer or null | no |  |  |
| `soma_dz_um` | number | no |  |  |
| `soma_px` | number or null | no |  |  |
| `soma_um` | number or null | no |  | Distance from its start to the soma (the Measure tool); null when cleared. |
| `soma_x` | number or null | no |  |  |
| `soma_xy_um` | number | no |  |  |
| `soma_y` | number or null | no |  |  |
| `source` | string | yes |  |  |
| `spline_p` | number or null | yes |  |  |
| `start_um` | number or null | yes |  |  |
| `strel` | number or null | yes |  |  |
| `threshold` | number or null | yes |  |  |
| `threshold_initial` | number or null | yes |  |  |
| `volume_tube_um3` | number | no |  |  |
| `volume_voxel_um3` | number | no |  |  |
| `width_um` | number or null | no |  |  |
| `window_um` | number or null | yes |  |  |
| `z_ais_end` | number | no |  | Ends from the slices: the AIS end found on the 3D route, a profile point. |
| `z_ais_start` | number | no |  | Ends from the slices: the AIS start found on the 3D route, a profile point. |
| `z_clipped` | number | no |  | 0 or 1. |
| `z_confidence` | number | no |  |  |
| `z_end` | number | no |  |  |
| `z_method` | string | no |  |  |
| `z_path` | array of any | no |  | The z of each pixel (a number), null outside the AIS. Z-stacks only. |
| `z_span_um` | number | no |  |  |
| `z_start` | number | no |  |  |
| `z_step_um` | number | no |  |  |

### APIKey

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `agent_key` | boolean | yes |  | A short-lived key another key made for itself (POST /api/keys/self/mint), usually an agent on MCP. |
| `created_at` | string (date-time) | yes |  |  |
| `created_by` | integer | no |  | The admin who made this key for its owner. Absent if the owner made it. |
| `created_by_name` | string | no |  |  |
| `display_name` | string | no |  | The key's owner. On the admin list only. |
| `expired` | boolean | yes |  |  |
| `expires_at` | string (date-time) | no |  |  |
| `id` | string | yes |  |  |
| `last_used_at` | string (date-time) | no |  |  |
| `live` | boolean | yes |  |  |
| `may_mint_keys` | boolean | yes |  | Whether this key may make keys for other accounts. Only the owner, or an instance admin on their own key, switches it on. |
| `may_sign_in` | boolean | yes |  | Whether this key may make a login link for its own account. |
| `minted_by_key` | string | yes |  | The key that made this one, or empty. Revoking that key revokes this one. |
| `name` | string | yes |  |  |
| `purpose` | string | no |  | What the key is for, when it is a special one: matlab_helper for a MATLAB helper's key. |
| `revoked` | boolean | yes |  |  |
| `revoked_at` | string (date-time) | no |  |  |
| `role` | string | yes | one of `admin`, `user`, `viewer` |  |
| `user_id` | integer | yes |  |  |

### AgentKey

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `agent_key` | boolean | yes |  | A short-lived key another key made for itself (POST /api/keys/self/mint), usually an agent on MCP. |
| `api_doc_url` | string | no |  | The API reference as Markdown; read it with the same Authorization header. |
| `base_url` | string | yes |  | This server's address. Every route in the API reference is under it. |
| `created_at` | string (date-time) | yes |  |  |
| `created_by` | integer | no |  | The admin who made this key for its owner. Absent if the owner made it. |
| `created_by_name` | string | no |  |  |
| `credential` | string | yes |  | Shown in this response only, and never recoverable. |
| `display_name` | string | no |  | The key's owner. On the admin list only. |
| `expired` | boolean | yes |  |  |
| `expires_at` | string (date-time) | no |  |  |
| `id` | string | yes |  |  |
| `last_used_at` | string (date-time) | no |  |  |
| `live` | boolean | yes |  |  |
| `may_mint_keys` | boolean | yes |  | Whether this key may make keys for other accounts. Only the owner, or an instance admin on their own key, switches it on. |
| `may_sign_in` | boolean | yes |  | Whether this key may make a login link for its own account. |
| `minted_by_key` | string | yes |  | The key that made this one, or empty. Revoking that key revokes this one. |
| `name` | string | yes |  |  |
| `purpose` | string | no |  | What the key is for, when it is a special one: matlab_helper for a MATLAB helper's key. |
| `revoke_url` | string | yes |  | POST here with the new key, body {}, to revoke it when the job is done. |
| `revoked` | boolean | yes |  |  |
| `revoked_at` | string (date-time) | no |  |  |
| `role` | string | yes | one of `admin`, `user`, `viewer` |  |
| `usage` | string | yes |  |  |
| `user_id` | integer | yes |  |  |

### AutoRun

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `batch_id` | integer | yes |  |  |
| `choices` | object | yes |  |  |
| `choices.engine` | string or null | yes |  | fast, or null for the original port. |
| `choices.general` | object | yes |  | Settings' general fields, as GET /api/ais/auto/defaults lists them. |
| `choices.settings` | object | yes |  | The method's settings. |
| `choices.threshold` | number | yes |  |  |
| `created_at` | string (date-time) | yes |  |  |
| `current` | string or null | yes |  | The image it is on. |
| `done` | integer | yes |  | Images worked through. |
| `errors` | array of object | yes |  |  |
| `errors[].error` | string | yes |  |  |
| `errors[].image` | string or null | yes |  | The image's key; null when the run failed between images. |
| `finished_at` | string (date-time) or null | yes |  |  |
| `found` | integer | yes |  | AIS that passed the filters. |
| `hidden` | integer | yes |  | AIS the filters left out. |
| `id` | string | yes |  |  |
| `images` | array of string | yes |  | The image keys it works through, in order. |
| `mark_done` | boolean | yes |  |  |
| `marked_done` | integer | yes |  |  |
| `saved` | integer | yes |  | AIS saved to the batch. |
| `skip_done` | boolean | yes |  |  |
| `started_at` | string (date-time) or null | yes |  |  |
| `state` | string | yes | one of `queued`, `running`, `finished`, `stopped`, `failed` |  |
| `total` | integer | yes |  | Images it will work through. |
| `user_id` | integer | yes |  | Who started it. |

### BulkReply

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `done` | integer | yes |  | How many items worked. |
| `failed` | integer | yes |  | How many did not. |
| `results` | array of [`BulkResult`](#bulkresult) | yes |  | One per item, in the order they were sent. |

### BulkResult

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `error` | string | no |  | When it failed: the route's words for why. |
| `index` | integer | yes |  | The item's place in items, from 0. |
| `ok` | boolean | yes |  |  |
| `reply` | object | no |  | When it worked: the route's own reply, if it has one. |
| `request_id` | string | no |  | On a 5xx: the reference that finds this failure in the log. |
| `status` | integer | no |  | When it failed: the status the route would have answered. |

### Error

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `code` | string | no | one of `not_authenticated`, `not_admin`, `view_only`, `session_only`, `owner_required`, `owner_protected`, `key_minting_off`, `service_account`, `not_found`, `invalid`, `conflict`, `rate_limited`, `forbidden`, `maintenance` | On a 4xx: why, for a program to branch on (error is for a person). The list is closed. |
| `error` | string | yes |  |  |
| `field` | string | no |  | On a 400 about one field: its name. |
| `request_id` | string | no |  | On a 5xx: the reference that finds this failure in the log. |

### IPNames

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `names` | array of object | yes |  |  |
| `names[].created_at` | string (date-time) | yes |  |  |
| `names[].name` | string | yes |  |  |
| `names[].target` | string | yes |  |  |

### Instance

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `accounts` | integer or null | yes |  | Accounts in the instance, its owner seat left out. null when it is not active. |
| `archived_at` | string (date-time) or null | yes |  |  |
| `auth_overrides` | object | yes |  |  |
| `auth_overrides.api_keys_off` | boolean | no |  |  |
| `auth_overrides.invite_links_off` | boolean | no |  |  |
| `auth_overrides.passwords_off` | boolean | no |  |  |
| `created_at` | string (date-time) | yes |  |  |
| `iid` | string | yes |  |  |
| `limits` | object | yes |  |  |
| `limits.max_accounts` | integer | yes | at least 0 | Accounts allowed. 0 uses the server's default. |
| `limits.requests_per_minute` | integer | yes | at least 0 | Requests per minute. 0 uses the server's default. |
| `limits.storage_bytes` | integer | yes | at least 0 | File bytes allowed. 0 uses the server's default. |
| `name` | string | yes |  |  |
| `status` | string | yes |  |  |

### InviteLink

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `created_by` | integer | yes |  |  |
| `created_by_name` | string | no |  |  |
| `expires_at` | string (date-time) | yes |  |  |
| `id` | string | yes |  |  |
| `label` | string | yes |  |  |
| `live` | boolean | yes |  |  |
| `max_uses` | integer | yes |  |  |
| `remaining` | integer | yes |  |  |
| `revoked` | boolean | yes |  |  |
| `role` | string | yes | one of `user`, `viewer` | The role each person who joins gets. |
| `used` | integer | yes |  |  |

### Job

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `interrupted` | boolean | yes |  |  |
| `interval_seconds` | integer | yes |  |  |
| `last_error` | string | no |  |  |
| `last_finished` | string (date-time) | no |  |  |
| `last_note` | string | no |  |  |
| `last_ok` | boolean or null | no |  |  |
| `last_started` | string (date-time) | no |  |  |
| `name` | string | yes |  |  |
| `next_due` | string (date-time) | yes |  |  |
| `running` | boolean | yes |  |  |
| `runs` | integer | yes |  |  |

### Joined

One of these:

1. An object:

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `display_name` | string | yes |  |  |
| `ok` | boolean | yes |  |  |

2. An object:

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `challenge` | string | yes |  |  |
| `two_factor` | boolean | yes |  |  |

### LogDay

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `date` | string | yes |  |  |
| `entries` | array of object | yes |  |  |
| `next` | integer or null | yes |  |  |

### LogDays

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `days` | array of object | yes |  |  |
| `dropped` | integer | yes |  |  |
| `settings` | object or null | yes |  | config.yaml's logs settings, for the owner only; null for an instance admin. |
| `total_bytes` | integer | yes |  |  |

### LoginLink

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `created_at` | string (date-time) | yes |  |  |
| `expires_at` | string (date-time) or null | yes |  | null when it never expires. |
| `last_used_at` | string (date-time) or null | yes |  |  |
| `max_uses` | integer | yes |  | Sign-ins it allows. 0 when unlimited. |
| `unlimited` | boolean | yes |  |  |
| `uses` | integer | yes |  | Sign-ins so far. |

### Maintenance

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `code` | string | yes | one of `maintenance` |  |
| `error` | string | yes |  |  |
| `maintenance` | string | yes | one of `read_only`, `full` |  |

### Me

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `account_role` | string | yes | one of `instance_admin`, `admin`, `user`, `viewer` |  |
| `announcement` | string | yes |  | server.announcement. Empty when there is none. |
| `api_doc_url` | string | yes |  | Where to read the API reference as a page for people: config/api.md in app.repo, or /docs/api when there is no repo. |
| `api_key_id` | string | no |  | API keys only. |
| `api_key_name` | string | no |  | API keys only. |
| `api_keys_enabled` | boolean | yes |  |  |
| `auth` | string | yes |  |  |
| `authenticated` | boolean | yes |  |  |
| `capabilities` | array of string | yes |  | The optional parts of that contract this app has on now: viewer_role, account_expiry, key_minting, invite_links, key_sign_in, service_accounts, key_grants, error_codes, key_rotation, admin_sessions, owner_sign_in, user_theme, instances, instance_admin_sign_in, user_data_copy, view_links, user_data_mirror. |
| `contract` | integer | yes |  | Which version of the portal contract this app speaks: the Portal contract section of the webserver skills' SKILL.md. |
| `csrf_token` | string | no |  | Browser sessions only. |
| `description` | string | yes |  | app.description. Empty when there is none. |
| `display_name` | string | yes |  |  |
| `has_password` | boolean | yes |  |  |
| `has_pin` | boolean | yes |  |  |
| `id` | integer | yes |  |  |
| `instance` | object or null | no |  | The instance this credential belongs to. Absent in control. |
| `instance.id` | string | yes |  |  |
| `instance.name` | string | no |  | The owner's name for it: for the owner only. |
| `invite_links_enabled` | boolean | yes |  | Whether invite links are on. |
| `is_owner` | boolean | yes |  |  |
| `key` | [`MeKey`](#mekey) | no |  | API keys only: what this key may do. |
| `kind` | string | yes | one of `person`, `service`, `owner` | person, or service for an account that only has API keys and is never signed into (ProjectPortal's own). |
| `login_link` | [`LoginLink`](#loginlink) or null | yes |  | Your own live login link, or null. |
| `logs_enabled` | boolean | yes |  |  |
| `logs_ui_clicks` | boolean | yes |  |  |
| `maintenance` | string | yes | one of `none`, `read_only`, `full` |  |
| `matlab_path` | string | no |  | Where MATLAB is on your computer, for your replay zips. Browser sessions only. |
| `may_mint_keys` | boolean | no |  | API keys only: whether this key may make keys for other accounts. |
| `mcp_doc_url` | string | yes |  | Where to read the MCP tools as a page for people: config/mcp.md in app.repo, or /docs/mcp when there is no repo. |
| `mcp_enabled` | boolean | yes |  | server.mcp: whether POST /mcp answers. |
| `mcp_url` | string | yes |  | Where to read the MCP reference: config/mcp.json in app.repo, or /api/mcp.json when there is no repo. Only with server.mcp on. |
| `openapi_url` | string | yes |  | Where to read this API's reference: config/api.json in app.repo, or /api/api.json when there is no repo. |
| `owner` | boolean | yes |  | Whether this is the owner's account: the same as is_owner, under portal contract v3's name. |
| `password_blocked` | boolean | yes |  |  |
| `passwords_enabled` | boolean | yes |  |  |
| `repo` | string | yes |  | app.repo without a trailing / or .git: where the source lives. Empty when it is not set. |
| `role` | string | yes | one of `instance_admin`, `admin`, `user`, `viewer` | The effective role: never higher than an API key's own. A viewer may read, and change nothing. |
| `scope` | string | yes |  | c for the owner's control session, else the id of the instance this credential belongs to. |
| `shortcuts` | map of array of string | yes |  | The keyboard shortcuts you rebound: each action's keys. An action left out keeps its default. |
| `show_about` | boolean | yes |  | app.show_about: whether the menu has About. |
| `skill` | string | no |  | The webserver skill this app was scaffolded from (go-webserver or python-webserver), from its .skill-origin.yaml. Absent when that is not known. |
| `skill_commit` | string | no |  | The skill's commit this app was scaffolded from or last upgraded to, from its .skill-origin.yaml. Absent when that is not known. |
| `theme_id` | string | yes |  | The theme you use. Empty: the first. |
| `themes` | array of [`Theme`](#theme) or null | yes |  | Your themes (see the Theme schema): your own list, else the app's defaults, else null for the built-in ones. |
| `themes_builtins` | integer | yes |  | Which built-in themes that list has seen (see builtins on POST /api/account/themes). |
| `themes_custom` | boolean | yes |  | Whether you have your own list rather than following the defaults. |
| `two_factor` | boolean | yes |  |  |
| `two_factor_enabled` | boolean | yes |  |  |
| `username` | string | yes |  |  |
| `version` | string | yes |  | The running build. dev when none was stamped. |
| `viewing` | object or null | no |  | Only for a browser opened through a view link: this account is being shown read-only to whoever holds the link. |
| `viewing.label` | string | yes |  |  |
| `viewing.link_id` | string | yes |  |  |
| `viewing.show_banner` | boolean | yes |  |  |

### MeKey

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `expires_at` | string (date-time) | no |  | When the key stops working. Absent when it never does. |
| `id` | string | yes |  |  |
| `may_mint_keys` | boolean | yes |  | Whether this key may make keys for other accounts. |
| `may_sign_in` | boolean | yes |  | Whether this key may make a login link for its own account. |
| `name` | string | yes |  |  |
| `role` | string | yes | one of `admin`, `user`, `viewer` | The key's own role. The role it acts with is the lower of this and the account's. |

### Measurement

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `a_x` | number | yes |  |  |
| `a_y` | number | yes |  |  |
| `b_x` | number | yes |  |  |
| `b_y` | number | yes |  |  |
| `batch_id` | integer | yes |  |  |
| `batch_name` | string | yes |  |  |
| `client_id` | string | no |  |  |
| `created_at` | string (date-time) | yes |  |  |
| `created_by` | integer | yes |  |  |
| `edited_at` | string (date-time) | no |  |  |
| `edited_by` | integer | no |  |  |
| `id` | integer | yes |  |  |
| `image` | string | yes |  |  |
| `label` | string | yes |  |  |
| `length_px` | number | yes |  |  |
| `length_um` | number | yes |  |  |
| `n` | integer | yes |  | Its number on the image, 1..k. |
| `pixconv` | number | yes |  |  |
| `rev` | integer | no |  |  |
| `type` | string | no |  | One of the team's measurement types, or empty. |

### Member

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `display_name` | string | yes |  |  |
| `id` | integer | yes |  |  |

### Mirror

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `created_at` | string (date-time) | yes |  |  |
| `created_by` | integer | yes |  |  |
| `from_user_id` | integer | yes |  |  |
| `id` | integer | yes |  |  |
| `last_error` | string | yes |  |  |
| `last_report` | array of [`MirrorPart`](#mirrorpart) | yes |  |  |
| `last_sync_at` | string (date-time) or null | yes |  |  |
| `not_mirrored` | array of [`UserDataNotCopied`](#userdatanotcopied) | yes |  |  |
| `on_name_clash` | string | yes |  |  |
| `to_user_id` | integer | yes |  |  |
| `two_way` | boolean | yes |  |  |

### MirrorPart

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `conflicts` | integer | yes |  | Two-way: records changed on both sides; the later change won. |
| `copied` | integer | yes |  | New records copied to the other side. |
| `deleted` | integer | yes |  | Copies deleted because their record was. |
| `name` | string | yes |  |  |
| `skipped` | integer | yes |  | Records left out: a name clash under skip, or one the part could not copy now. |
| `updated` | integer | yes |  | Copies brought up to date. |

### NewAPIKey

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `agent_key` | boolean | yes |  | A short-lived key another key made for itself (POST /api/keys/self/mint), usually an agent on MCP. |
| `created_at` | string (date-time) | yes |  |  |
| `created_by` | integer | no |  | The admin who made this key for its owner. Absent if the owner made it. |
| `created_by_name` | string | no |  |  |
| `credential` | string | yes |  | Shown in this response only, and never recoverable. |
| `display_name` | string | no |  | The key's owner. On the admin list only. |
| `expired` | boolean | yes |  |  |
| `expires_at` | string (date-time) | no |  |  |
| `id` | string | yes |  |  |
| `last_used_at` | string (date-time) | no |  |  |
| `live` | boolean | yes |  |  |
| `may_mint_keys` | boolean | yes |  | Whether this key may make keys for other accounts. Only the owner, or an instance admin on their own key, switches it on. |
| `may_sign_in` | boolean | yes |  | Whether this key may make a login link for its own account. |
| `minted_by_key` | string | yes |  | The key that made this one, or empty. Revoking that key revokes this one. |
| `name` | string | yes |  |  |
| `purpose` | string | no |  | What the key is for, when it is a special one: matlab_helper for a MATLAB helper's key. |
| `revoked` | boolean | yes |  |  |
| `revoked_at` | string (date-time) | no |  |  |
| `role` | string | yes | one of `admin`, `user`, `viewer` |  |
| `user_id` | integer | yes |  |  |

### PortalAccount

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `display_name` | string | yes |  |  |
| `id` | integer | yes |  |  |
| `keys` | array of [`APIKey`](#apikey) | yes |  | Its live keys, newest first. |
| `signs_in_owner` | boolean | yes |  | Whether it may sign you, the owner, in (owner_sign_in). |

### PruneResult

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `bytes_after` | integer | yes |  |  |
| `bytes_before` | integer | yes |  |  |
| `compressed` | integer | yes |  |  |
| `deleted` | integer | yes |  |  |

### Revoked

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `api_keys` | integer | yes |  |  |
| `login_links` | integer | yes |  |  |
| `passwords` | integer | yes |  |  |
| `sessions` | integer | yes |  |  |

### RotatedKey

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `credential` | string | yes |  | The key's new credential, shown in this response only. The old one stopped working. |

### Session

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `created_at` | string (date-time) | yes |  |  |
| `current` | boolean | yes |  |  |
| `expires_at` | string (date-time) | yes |  |  |
| `id` | string | yes |  |  |
| `ip` | string | no |  |  |
| `ip_name` | string | no |  | What the owner calls this address on the Logs screen. The owner's own list only. |
| `label` | string | no |  | The name you gave this device. |
| `last_seen_at` | string (date-time) | no |  |  |
| `user_agent` | string | no |  |  |

### SettingsResult

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `applied` | array of string or null | yes |  |  |
| `changes` | array of object or null | yes |  |  |
| `restart` | array of string or null | yes |  |  |
| `scripts` | array of string or null | yes |  |  |
| `unchanged` | array of string or null | yes |  |  |
| `version` | string | yes |  |  |

### SettingsSnapshot

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `error` | object or null | yes |  |  |
| `error.at` | string (date-time) | yes |  |  |
| `error.message` | string | yes |  |  |
| `error.origin` | string | yes |  |  |
| `file` | string | yes |  |  |
| `in_container` | boolean | yes |  |  |
| `secret_file` | string | yes |  |  |
| `sections` | array of object | yes |  |  |
| `sections[].help` | string | yes |  |  |
| `sections[].keys` | array of object | yes |  |  |
| `sections[].keys[].apply` | string | yes |  |  |
| `sections[].keys[].default` | any | yes |  |  |
| `sections[].keys[].file_only` | boolean | yes |  | A path: change it in config.yaml, never here. |
| `sections[].keys[].help` | string | yes |  |  |
| `sections[].keys[].in_file` | boolean | yes |  |  |
| `sections[].keys[].key` | string | yes |  |  |
| `sections[].keys[].locked` | boolean | yes |  |  |
| `sections[].keys[].name` | string | yes |  |  |
| `sections[].keys[].pending_restart` | boolean | yes |  |  |
| `sections[].keys[].running` | any | yes |  |  |
| `sections[].keys[].type` | string | yes |  |  |
| `sections[].keys[].value` | any | yes |  |  |
| `sections[].name` | string | yes |  |  |
| `stale` | boolean | yes |  |  |
| `version` | string | yes |  | Send it back when saving: a changed file is refused with a 409. |
| `writable` | boolean | yes |  |  |

### SignIn

One of these:

1. An object:

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `ok` | boolean | yes |  |  |

2. An object:

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `challenge` | string | yes |  |  |
| `two_factor` | boolean | yes |  |  |

### Theme

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `accent` | string | yes |  | The main color: what you can press. |
| `background` | string | no |  | The page. Left out: the mode's own. |
| `button` | object or null | no |  | How the theme's buttons look. A choice left out is the default (rounded, normal, raised, normal). |
| `button.case` | string | no | one of `normal`, `upper` |  |
| `button.depth` | string | no | one of `flat`, `raised`, `glossy` |  |
| `button.shape` | string | no | one of `square`, `soft`, `rounded`, `pill` |  |
| `button.weight` | string | no | one of `normal`, `medium`, `bold` |  |
| `dark` | object or null | no |  | A light theme's colors for dark mode, kept while it is light. Switching the theme to dark swaps them in. A light theme's light (or a dark theme's dark) is dropped. |
| `dark.accent` | string | yes |  | The main color: what you can press. |
| `dark.background` | string | no |  | The page. Left out: the mode's own. |
| `dark.overrides` | map of string | no |  | Worked-out colors replaced by name: text, accent, accentFg, accentText, second, secondFg, secondText, link, navLink, background, surface, nested, chrome, bar (the bar across the top), barText, info, infoBorder, border, rowOdd and rowEven (alternating table rows), and for each button variant V (Secondary, Success, Danger, Warning, Info, Light, Dark) btnV, btnVFg and btnVText. Leaving one out puts the readable color back. |
| `dark.second` | string | yes |  | Says where you are: active nav item, headings, info. |
| `dark.surface` | string | no |  | Cards. Left out: the mode's own. |
| `id` | string | yes |  | Lower-case letters, digits, - and _, up to 32. |
| `light` | object or null | no |  | A dark theme's colors for light mode, kept while it is dark. Switching the theme to light swaps them in. |
| `light.accent` | string | yes |  | The main color: what you can press. |
| `light.background` | string | no |  | The page. Left out: the mode's own. |
| `light.overrides` | map of string | no |  | Worked-out colors replaced by name: text, accent, accentFg, accentText, second, secondFg, secondText, link, navLink, background, surface, nested, chrome, bar (the bar across the top), barText, info, infoBorder, border, rowOdd and rowEven (alternating table rows), and for each button variant V (Secondary, Success, Danger, Warning, Info, Light, Dark) btnV, btnVFg and btnVText. Leaving one out puts the readable color back. |
| `light.second` | string | yes |  | Says where you are: active nav item, headings, info. |
| `light.surface` | string | no |  | Cards. Left out: the mode's own. |
| `mode` | string | yes | one of `light`, `dark` |  |
| `name` | string | yes |  | 1 to 60 characters. |
| `overrides` | map of string | no |  | Worked-out colors replaced by name: text, accent, accentFg, accentText, second, secondFg, secondText, link, navLink, background, surface, nested, chrome, bar (the bar across the top), barText, info, infoBorder, border, rowOdd and rowEven (alternating table rows), and for each button variant V (Secondary, Success, Danger, Warning, Info, Light, Dark) btnV, btnVFg and btnVText. Leaving one out puts the readable color back. |
| `second` | string | yes |  | Says where you are: active nav item, headings, info. |
| `surface` | string | no |  | Cards. Left out: the mode's own. |

### User

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `created_at` | string (date-time) | yes |  |  |
| `disabled` | boolean | yes |  | Switched off, or its expiry has passed. |
| `display_name` | string | yes |  |  |
| `expired` | boolean | yes |  | Whether expires_at has passed. |
| `expires_at` | string (date-time) or null | yes |  | When the account stops working, or null for never. |
| `has_password` | boolean | yes |  |  |
| `id` | integer | yes |  |  |
| `kind` | string | yes | one of `person`, `service`, `owner` | person; service for an account with API keys only (ProjectPortal's own); owner for the owner's own account in an instance. |
| `login_link` | [`LoginLink`](#loginlink) or null | yes |  | The account's live login link, or null. |
| `owner` | boolean | yes |  |  |
| `password_blocked` | boolean | yes |  |  |
| `role` | string | yes | one of `instance_admin`, `admin`, `user`, `viewer` |  |
| `two_factor` | boolean | yes |  |  |
| `username` | string | yes |  | Empty until a password is set. |

### UserDataNotCopied

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `name` | string | yes |  |  |
| `reason` | string | yes |  |  |

### UserDataPart

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `clashes` | array of string | yes |  | The source's names the target already had, at most 50; the counts cover the rest. |
| `copied` | integer | yes |  | Records copied as new ones. |
| `merged` | integer | yes |  | Records whose items went into the target's record of the same name (on_name_clash merge). |
| `name` | string | yes |  | The part: a kind of record, as the app registered it. |
| `skipped` | integer | yes |  | Records not copied: a name clash under skip, or what the target already had of its own. |

### ViewLink

| Field | Type | Required | Limits | Description |
|---|---|---|---|---|
| `auto_open` | boolean | yes |  | Whether the view opens without the visitor pressing Open view. |
| `created_at` | string (date-time) | yes |  |  |
| `created_by` | integer | yes |  | Who made it: the account itself, or an admin. |
| `expires_at` | string (date-time) or null | yes |  | null when it never expires. |
| `id` | string | yes |  |  |
| `label` | string | yes |  |  |
| `last_used_at` | string (date-time) or null | yes |  |  |
| `live` | boolean | yes |  | Whether it still opens the account: not revoked, expired or used up. |
| `max_uses` | integer | yes |  | Visits it allows. 0 when unlimited. |
| `revoked_at` | string (date-time) or null | yes |  |  |
| `show_banner` | boolean | yes |  | Whether the visitor sees a banner saying this is a read-only view. |
| `user_id` | integer | yes |  |  |
| `uses` | integer | yes |  | Visits so far. |
