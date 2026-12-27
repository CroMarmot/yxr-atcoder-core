from pydantic import BaseModel


class ProblemTestCase(BaseModel):
  title: str
  input: str = ''
  output: str = ''