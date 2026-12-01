from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator
)


class Authentication(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )
    username: str = Field(

        min_length=1
    )
    
    password: str  = Field(
        default=None,
        max_length=2000
    )


class AuthenticationResponse(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )
    
    token_hash: str
    
    model_config = ConfigDict(from_attributes=True)


class CheckUser(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )
    username: str = Field(

        min_length=1
    )

