# Two-person workflow

For every feature:

1. Agree on the user behavior.
2. Agree on the API contract: method, URL, request, response, errors, permissions.
3. Backend developer implements the endpoint and tests.
4. Frontend developer builds against mock data using the same contract.
5. Replace the mock with the real endpoint.
6. Test the complete flow before starting too many new features.

Do not expose raw database entities to the frontend. Use deliberate request and response models.
