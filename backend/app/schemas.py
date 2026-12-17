from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, EmailStr, Field


# ---------- Auth ----------
class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class UserSummary(BaseModel):
    id: int
    email: str
    full_name: str
    role: str
    is_active: bool
    last_login_at: Optional[datetime] = None


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserSummary


class ChangePasswordRequest(BaseModel):
    current_password: str
    new_password: str = Field(min_length=8)


# ---------- Admin Users ----------
class AdminCreateUserRequest(BaseModel):
    email: EmailStr
    full_name: str = Field(min_length=2, max_length=255)
    password: str = Field(min_length=8)
    role: Literal["admin", "trainee"] = "trainee"
    track_ids: list[int] = Field(default_factory=list)


class AdminUpdateUserRequest(BaseModel):
    full_name: Optional[str] = Field(default=None, min_length=2, max_length=255)
    email: Optional[EmailStr] = None
    role: Optional[Literal["admin", "trainee"]] = None
    is_active: Optional[bool] = None


class AdminResetPasswordRequest(BaseModel):
    new_password: str = Field(min_length=8)


class AdminAssignTracksRequest(BaseModel):
    track_ids: list[int]


# ---------- Topics & Resources ----------
class AdminUpdateTopicRequest(BaseModel):
    learning_content: Optional[str] = None
    manual_estimated_minutes: Optional[int] = Field(default=None, ge=1, le=600)
    short_description: Optional[str] = None
    learning_objectives: Optional[str] = None


class AdminAddResourceRequest(BaseModel):
    title: str = Field(min_length=1, max_length=500)
    resource_format: Optional[str] = Field(default="External Resource", max_length=120)
    url: Optional[str] = Field(default=None, max_length=1000)


# ---------- Reading Tracking ----------
class ReadingStartResponse(BaseModel):
    session_id: int
    topic_id: int
    opened_at: datetime
    visit_count: int
    total_active_seconds: int


class ReadingHeartbeatRequest(BaseModel):
    session_id: int
    delta_seconds: int = Field(ge=0, le=60)
    is_visible: bool = True
    is_active_interaction: bool = True


class ReadingCloseRequest(BaseModel):
    session_id: int
    final_delta_seconds: int = Field(default=0, ge=0, le=60)


# ---------- Quiz & Questions ----------
class AdminUpdateQuizRequest(BaseModel):
    time_limit_minutes: Optional[int] = Field(default=None, ge=1, le=180)
    passing_percentage: Optional[int] = Field(default=None, ge=1, le=100)
    max_attempts: Optional[int] = Field(default=None, ge=0, le=50)
    cooldown_minutes: Optional[int] = Field(default=None, ge=0, le=10080)
    require_admin_approval: Optional[bool] = None
    scoring_policy: Optional[Literal["highest", "latest"]] = None
    is_active: Optional[bool] = None


class QuestionOptionInput(BaseModel):
    option_key: Literal["A", "B", "C", "D"]
    option_text: str = Field(min_length=1)
    is_correct: bool


class AdminCreateQuestionRequest(BaseModel):
    question_text: str = Field(min_length=20)
    explanation: str = Field(min_length=5)
    difficulty_level: Literal["Foundation", "Intermediate", "Advanced"] = "Intermediate"
    options: list[QuestionOptionInput] = Field(min_length=4, max_length=4)


class AdminUpdateQuestionRequest(BaseModel):
    question_text: Optional[str] = Field(default=None, min_length=20)
    explanation: Optional[str] = Field(default=None, min_length=5)
    difficulty_level: Optional[Literal["Foundation", "Intermediate", "Advanced"]] = None
    is_active: Optional[bool] = None
    options: Optional[list[QuestionOptionInput]] = Field(default=None, min_length=4, max_length=4)


class AdminBulkImportQuestionsRequest(BaseModel):
    questions: list[AdminCreateQuestionRequest]


class SaveAnswerItem(BaseModel):
    question_id: int
    selected_option_id: Optional[int] = None


class SaveAnswersRequest(BaseModel):
    answers: list[SaveAnswerItem]


class SubmitQuizRequest(BaseModel):
    answers: Optional[list[SaveAnswerItem]] = None


# ---------- Activity Monitoring ----------
class ActivityLogCreateRequest(BaseModel):
    event_type: str = Field(min_length=2, max_length=80)
    category: Literal["confirmed_browser_event", "suspicious_indicator"] = "confirmed_browser_event"
    severity: Literal["low", "medium", "high"] = "medium"
    track_id: Optional[int] = None
    module_id: Optional[int] = None
    topic_id: Optional[int] = None
    quiz_id: Optional[int] = None
    attempt_id: Optional[int] = None
    details: Optional[str] = Field(default=None, max_length=2000)
