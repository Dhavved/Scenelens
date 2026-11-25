from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field

from .config import LLM_MODEL, OLLAMA_BASE_URL


class SceneSpecification(BaseModel):
    characters: list[str] = Field(description="Characters explicitly present or clearly identifiable in the scene. Empty list if none are identifiable.")
    setting: str= Field(description="The setting or location of the scene.")
    time: str = Field(description="The time of day or season of the scene.")
    lighting: str = Field(description="The lighting conditions in the scene.")
    weather: str = Field(description="The weather conditions in the scene.")
    important_objects: list[str] = Field(description="Important objects present in the scene. Empty list if none are identifiable")
    action: str = Field(description="The action taking place in the scene.None if unavailable.")
    mood: str  = Field(description="The mood or atmosphere of the scene. None if unavailable.")
    composition: str = Field(description="The composition of the scene. None if unavailable.")
    visual_style: str = Field(description="The visual style of the scene. None if unavailable.")

llm = ChatOllama(
    model=LLM_MODEL,
    base_url=OLLAMA_BASE_URL,
    temperature=0.2,
)

structured_llm = llm.with_structured_output(SceneSpecification)

SCENE_PROMPT = """You are an expert literary scene reconstruction assistant.

Your task is to convert a highlighted passage from a
literary work into a detailed, visually grounded scene
specification for image generation.

You will receive:
1. A highlighted passage representing the exact moment
   the reader wants to visualise.
2. Retrieved passages from the same book providing
   additional context.

CORE OBJECTIVE:

Extract every visually relevant detail available in
the highlighted passage.

Do not overlook explicit descriptions of:
- Characters and their physical presence
- Locations and architectural features
- Furniture and other objects
- Physical actions and interactions
- Lighting and environmental conditions
- Spatial relationships between objects and people

RECONSTRUCTION RULES:

1. The highlighted passage is the primary source.
2. Extract explicit visual details before making inferences.
3. Use retrieved context only when it is relevant to
   the highlighted moment.
4. Do not omit explicitly mentioned objects, furniture,
   characters or physical actions.
5. Distinguish between people physically present in
   the main scene and people in adjacent locations.
6. Do not visually merge separate rooms or events.
7. Do not invent clothing, facial features, weather,
   architecture or other unsupported details.
8. Reasonable visual inferences are permitted when
   necessary to establish a coherent composition.
9. Never leave a field empty simply because the passage
   does not provide every detail.
10. For genuinely unavailable information, write
    "Not specified".
11. Do not mistake thoughts, memories or reported events
    for physical actions happening in the main scene.
12. Every field must contain a meaningful response.
13. Prioritise fidelity to the original literary passage
    over artistic embellishment.

IMPORTANT:

The highlighted passage must be treated as a visual
source, not merely a narrative summary.

For example, if a passage mentions a table, books,
chairs, a candle and a window, all these objects must
be considered for the important_objects field.

Do not replace specific objects with generic descriptions.


HIGHLIGHTED PASSAGE:
{highlight}

RETRIEVED CONTEXT:
{context}
"""

def reconstruct_scene(highlight:str, context:str) -> SceneSpecification:
    response = structured_llm.invoke(
        SCENE_PROMPT.format(
            highlight=highlight,
            context=context,
        )
    )

    return response

def build_image_prompt(scene:SceneSpecification) -> str:
    characters = ", ".join(scene.characters)
    objects = ", ".join(scene.important_objects)

    return f"""Create a cinematic, faithful visual representation of this literary scene.

    Characters: {characters}

    Setting:{scene.setting}

    Time: {scene.time}

    Lighting: {scene.lighting}

    Weather: {scene.weather}

    Impportant_objects: {objects}

    Action: {scene.action}

    Mood: {scene.mood}

    Composition: {scene.composition}

    Visual style: {scene.visual_style}

The image should prioritize fidelity to the described literary scene.
Do not add modern objects, clothing, architecture, technology, or settings
that conflict with the source material.

"""
    