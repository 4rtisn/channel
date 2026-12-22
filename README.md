# The Artisan

This repository holds the code and lesson folders for The Artisan YouTube channel.

Each course lives in its own folder. Code is added lesson by lesson while the videos are recorded.

## Current course: FastAPI

The first course in this repository is FastAPI. It teaches how to build an HTTP API in Python with FastAPI. You start with a first app and a route, then add path and query parameters, Pydantic models, request bodies, and response models. After that you inject dependencies, add middleware, handle errors, publish the OpenAPI schema, and finish with a small CRUD API.

The lesson folders are empty for now. Code is added lesson by lesson.

### Lessons

1. `fastapi/01_fastapi_explained` — Create a FastAPI app, add a route, and call it.
2. `fastapi/02_path_and_query_parameters` — Read values from the URL path and the query string.
3. `fastapi/03_pydantic_models` — Validate and serialize data with Pydantic models.
4. `fastapi/04_request_body` — Accept JSON bodies and reject invalid payloads.
5. `fastapi/05_response_models` — Control the JSON a route is allowed to return.
6. `fastapi/06_dependency_injection` — Share setup code across routes with Depends.
7. `fastapi/07_middleware` — Run code around every request.
8. `fastapi/08_error_handling` — Return clear HTTP errors.
9. `fastapi/09_openapi_and_docs` — Read and shape the OpenAPI schema and the docs pages.
10. `fastapi/10_crud_api` — Build create, read, update, and delete on a small API.
