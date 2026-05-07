# Requirements — Tasks API

## User Story

> "As a user, I want to create, list, and delete tasks so that I can manage my to-do list via an API."

---

## Functional Requirements

### FR-1: Create Task
- **WHEN** a POST request is sent to `/tasks` with a valid JSON body containing `title`
- **THEN** the system SHALL create a new task with a unique ID, status `pending`, and timestamp `createdAt`
- **AND** return HTTP 201 with the created task object

### FR-2: Validate Task Title
- **WHEN** a POST request is sent to `/tasks` without `title` or with an empty/whitespace-only `title`
- **THEN** the system SHALL return HTTP 400 with a descriptive error message
- **AND** the task SHALL NOT be persisted

### FR-3: Validate Field Lengths
- **WHEN** `title` exceeds 200 characters OR `description` exceeds 1000 characters
- **THEN** the system SHALL return HTTP 400 with a descriptive error message

### FR-4: List Tasks
- **WHEN** a GET request is sent to `/tasks`
- **THEN** the system SHALL return HTTP 200 with all tasks sorted by `createdAt` descending
- **AND** the response SHALL include a `count` field with the total number of tasks

### FR-5: Delete Task
- **WHEN** a DELETE request is sent to `/tasks/{id}` with a valid existing task ID
- **THEN** the system SHALL remove the task from storage
- **AND** return HTTP 200 with a confirmation message

### FR-6: Delete Non-Existent Task
- **WHEN** a DELETE request is sent to `/tasks/{id}` with an ID that does not exist
- **THEN** the system SHALL return HTTP 404 with a descriptive error message

### FR-7: Unsupported Methods
- **WHEN** a request is made with an HTTP method not mapped to any route
- **THEN** the system SHALL return HTTP 405 with a descriptive error message

---

## Non-Functional Requirements

### NFR-1: Availability
- The API SHALL be serverless and scale automatically with demand (AWS Lambda + API Gateway).

### NFR-2: Latency
- P99 response time SHALL be under 2 seconds for all endpoints under normal load.

### NFR-3: Data Persistence
- Tasks SHALL be persisted in DynamoDB with on-demand billing mode.

### NFR-4: CORS
- All responses SHALL include CORS headers to allow browser-based clients.

### NFR-5: Security
- Lambda SHALL have only the minimum required DynamoDB permissions (PutItem, Scan, GetItem, DeleteItem).

---

## Acceptance Criteria

| ID   | Criterion                                                                 |
|------|---------------------------------------------------------------------------|
| AC-1 | POST /tasks with valid title returns 201 and task object with id/status   |
| AC-2 | POST /tasks without title returns 400                                     |
| AC-3 | POST /tasks with title > 200 chars returns 400                            |
| AC-4 | GET /tasks returns 200 with tasks array and count                         |
| AC-5 | DELETE /tasks/{id} with valid id returns 200                              |
| AC-6 | DELETE /tasks/{id} with unknown id returns 404                            |
| AC-7 | Any unsupported method returns 405                                        |
