from dataclasses import dataclass
from typing import List, Dict, Optional


@dataclass
class MangaAPIResponse:
    result: str
    response: str
    data: List["MangaData"]
    limit: int
    offset: int
    total: int


@dataclass
class MangaData:
    id: str
    type: str
    attributes: "MangaAttributes"
    relationships: List["Relationship"]


@dataclass
class MangaAttributes:
    title: Dict[str, str]
    altTitles: List[Dict[str, str]]
    description: Dict[str, str]
    isLocked: bool
    links: Dict[str, str]
    officialLinks: Optional[
        dict
    ]  # None in your example, can be replaced with specific structure
    originalLanguage: str
    lastVolume: str
    lastChapter: str
    publicationDemographic: Optional[str]
    status: str
    year: int
    contentRating: str
    tags: List["MangaTag"]
    state: str
    chapterNumbersResetOnNewVolume: bool
    createdAt: str
    updatedAt: str
    version: int
    availableTranslatedLanguages: List[str]
    latestUploadedChapter: str


@dataclass
class MangaTag:
    id: str
    type: str
    attributes: "TagAttributes"
    relationships: List["Relationship"]


@dataclass
class TagAttributes:
    name: Dict[str, str]
    description: Dict[str, str]
    group: str
    version: int


@dataclass
class Relationship:
    id: str
    type: str
    related: Optional[str] = None
