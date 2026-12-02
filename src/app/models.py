from pydantic import BaseModel, Field, model_validator


class Chunk(BaseModel):
    id: str
    source: str
    position: int = Field(ge=0)
    text: str
    word_count: int = Field(ge=0)


class Settings(BaseModel):
    size: int = Field(default=200, gt=0)
    overlap: int = Field(default=40, ge=0)

    @model_validator(mode="after")
    def validate_overlap(self) -> "Settings":
        if self.overlap >= self.size:
            raise ValueError("Overlap must be smaller than chunk size.")
        return self
