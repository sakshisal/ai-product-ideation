from fastapi import APIRouter
from pydantic import BaseModel

from backend.rag.retriever import retrieve
from backend.llm.generator import generate_product_description
from backend.diffusion.image_gen import generate_image

router = APIRouter()


class IdeaRequest(BaseModel):
    idea: str


@router.post("/generate")
def generate_product(data: IdeaRequest):
    idea = data.idea

    context = retrieve(idea)
    description = generate_product_description(context, idea)
    image_path = generate_image(idea)

    return {
        "idea": idea,
        "context": context,
        "description": description,
        "image": image_path,
    }