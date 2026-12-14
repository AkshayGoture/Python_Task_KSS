1. What is CRUD in FastAPI?
   –CRUD stands for Create, Read, Update, and Delete operations.

2. Why do we use the POST method for inserting data?
   –POST is used to send new data to the server and create a resource.

3. Difference between PUT and PATCH?
   –PUT updates the entire resource, whereas PATCH updates only specific fields.

4. What is a path parameter?
   –A path parameter is a value passed in the URL to identify a specific resource.

5. What is the request body in FastAPI?
   –The request body is the data sent by the client to the server, usually in JSON format.

6. Why do we use Pydantic models?
   –Pydantic models are used for data validation, type checking, and defining data structures.

7. What status code is returned for successful deletion?
   –204 No Content is commonly returned for successful deletion.

8. How can we check whether a student exists before updating?
   –We check whether the student ID exists in the database or dictionary before updating.

9. What happens if duplicate IDs are inserted?
   –A Python dictionary overwrites the existing value, whereas a database primary key rejects duplicate IDs.

10. How does FastAPI automatically generate Swagger UI?
   –FastAPI uses type hints, Pydantic models, and route definitions to generate OpenAPI documentation automatically at /docs.
