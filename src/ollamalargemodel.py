from ollama import chat
from pydantic import BaseModel


class Summary_output(BaseModel):
    summary: str
    keypoints:list[str]


class Summarize():
    def __init__(self):
        self.model= "llama3.2:latest"
    def CallModel(self,prompt):
        response = chat(
            model=self.model,
            messages=[
                {
                    'role': 'system',
                    'content': 'you are to analyse the content of the given article and return a short coincised summary of the entire article with atleast five key points. summary and key points should be strictly based on the article given and not any external data that you know about.'
                },
                {
                    'role': 'user',
                    'content': f"analyse the content of this article {prompt} response should only based on the article given and it should be shor, after a short summary of the entire article, list down atleast five key points"
                },
            ],
            format=Summary_output.model_json_schema(),
            options={'num_gpu':0}
        )
        res_output = Summary_output.model_validate_json(response.message.content)
        print(type(res_output))
        return res_output