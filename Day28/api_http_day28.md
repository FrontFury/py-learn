# Day 28 — API (Application Programming Interface) & HTTP Protocol

## 1. API & RESTful API
- **Web API:** An interface allowing communication between applications, typically using **JSON** or **XML** format.
- **RESTful API:** Uses standard HTTP methods (`GET`, `POST`, `PUT`, `DELETE`) for CRUD operations.

## 2. Structure of HTTP Messages
1. **Initial Line** (`GET / HTTP/1.1` or `HTTP/1.0 200 OK`)
2. **Header Fields** (`Host`, `User-Agent`, `Content-Type`, `Content-Length`)
3. **Blank Line** (CRLF)
4. **Message Body** (Optional payload)

## 3. Common Status Codes
- `200 OK`: Request succeeded.
- `404 Not Found`: Resource not found.
- `500 Server Error`: Internal server error.

## 4. HTTP Request Methods (CRUD)
- **`GET`**: Retrieve data (Read).
- **`POST`**: Create/send data (Create).
- **`PUT`**: Update/replace existing data (Update).
- **`DELETE`**: Remove data (Delete).
