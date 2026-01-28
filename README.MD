Custom Authentication & Authorization System (RBAC)
📌 Overview

This project is a backend application implementing a custom authentication and authorization system using Django and Django REST Framework.

The key goal of the project is not to rely entirely on framework-provided permission systems, but instead to design and implement a custom Role-Based Access Control (RBAC) model that clearly defines:

who the user is (authentication)

which resources exist

what actions can be performed on those resources

under what rules access is granted or denied

The project is designed as a test assignment and focuses on architecture clarity, correctness, and extensibility rather than UI or business complexity.

🧩 Technology Stack

Python

Django

Django REST Framework (DRF)

PostgreSQL

JWT (SimpleJWT)

🔐 Authentication
User Model

A custom user model is implemented with the following characteristics:

Authentication by email + password

Passwords are securely hashed

Soft delete support (is_active = False)

Authentication Flow

Registration — creates a new active user

Login — returns JWT access token

Logout — client-side token discard (stateless JWT)

Soft delete — user becomes inactive and cannot authenticate

JWT

JWT is used for stateless authentication

User identification is done via user_id claim

Authentication is handled by JWTAuthentication

🛂 Authorization (RBAC)
Concept

The authorization system is based on Role-Based Access Control with explicit permissions.

Core entities:

User — system user

Role — a named role (e.g. user, admin)

Permission — (action, resource) pair

UserRole — assigns roles to users

RolePermission — assigns permissions to roles

Permission Model

A permission is defined as:

(action, resource)

Examples:

read:project

create:invoice

delete:user

⭐ Wildcard Permissions

The system supports wildcard permissions using the value any.

Examples:

read:any — read access to all resources

any:project — any action on project

any:any — full system access (administrator)

Permission Resolution Order

When checking access, the system evaluates permissions in the following order:

(action, resource)

(action, any)

(any, resource)

(any, any)

Access is granted if any match is found.

🧠 Permission Logic

Permission checks are centralized in a single function:

user_has_permission(user, action, resource)

This ensures:

no hardcoded role checks

consistent access logic

easy extensibility

DRF integration is done via a custom permission class:

HasAccess

Each API view explicitly declares required permissions:

required_permission = ("read", "project")
🌐 API Behavior
Scenario	HTTP Status
Not authenticated	401 Unauthorized
Authenticated, but no access	403 Forbidden
Access granted	200 OK
🧪 Testing

The permission system is covered by unit tests:

Permission resolution logic

Wildcard permissions (any:any)

DRF permission class behavior

Tests are executed using Django test runner:

python manage.py test authentication
📦 Mock Business Resources

To demonstrate the authorization system, mock API endpoints are implemented.

They simulate access to business objects without creating real database tables.

The endpoints return:

a mock list of objects if access is granted

401 / 403 errors otherwise

🧱 Design Principles

Explicit access rules

Centralized permission logic

Stateless authentication

No role-based branching in business code

Easy to extend with new roles and permissions

🚀 Summary

This project demonstrates:

custom authentication flow

production-style RBAC authorization

wildcard permissions

clean separation of concerns

testable and extensible access control logic

It is suitable as a foundation for real-world backend systems requiring fine-grained access management.