from fastapi import APIRouter
router=APIRouter()
@router.get("/users")
def get_data():
    return "get data"

@router.put("/users/put")
def put_data():
    return "put data"+" name"+" id"

@router.post("/users/post")
def post_data():
    return "post data"+" id"

@router.patch("/users/patch")
def patch_data():
    return "patch data"

@router.delete("/users/delete")
def delete_data():
    return "delete data"

