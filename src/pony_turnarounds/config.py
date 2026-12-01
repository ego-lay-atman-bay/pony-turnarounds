from pathlib import Path

from pydantic import BaseModel, Field
import yaml

from .typings import RenderEngine

class ResolutionConfig(BaseModel):
    width: int = 720
    height: int = 540

class RenderConfig(BaseModel):
    output: str
    fps: float = 10
    frames: int = 100
    scrolling_texture_cycles: float = 2
    camera_margin: float = 0.5
    ask_review: bool = False
    translucent_engine: RenderEngine = 'CYCLES'
    review_frame: int = 25
    resolution: ResolutionConfig = Field(default_factory = ResolutionConfig)
    transparent: bool = True

class DiscordConfig(BaseModel):
    token: str = ''
    review_channel: int | None = None
    approver_user: int | None = None
    output_channels: list[int] = Field(default_factory = list)
    preview_timeout: int = 30

class WikiConfig(BaseModel):
    url: str = ''
    username: str = ''
    password: str = ''

class Config(BaseModel):
    render: RenderConfig
    discord: DiscordConfig = Field(default_factory = DiscordConfig)
    wiki: WikiConfig = Field(default_factory = WikiConfig)

    base_folder: Path | None = None

def load_config(input_file: str | Path) -> Config:
    input_file = Path(input_file)
    
    with open(input_file, 'r', encoding = 'utf-8') as file:
        data = yaml.safe_load(file)
    
    config = Config.model_validate(data)
    if not config.base_folder:
        config.base_folder = input_file.parent
    
    return config
