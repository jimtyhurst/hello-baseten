import marimo

__generated_with = "0.14.17"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    from openai import OpenAI
    from dotenv import load_dotenv
    import os
    return OpenAI, load_dotenv, mo, os


@app.cell
def _(load_dotenv, os):
    load_dotenv()
    BASETEN_API_KEY = os.getenv("BASETEN_API_KEY")
    return (BASETEN_API_KEY,)


@app.cell
def _(BASETEN_API_KEY, OpenAI):
    client = OpenAI(
        api_key=BASETEN_API_KEY,
        base_url="https://inference.baseten.co/v1"
    )
    return (client,)


@app.cell
def _(client):
    response = client.chat.completions.create(
        model="meta-llama/Llama-4-Scout-17B-16E-Instruct",
        messages=[
            {
                "role": "user",
                "content": "Write a print statement in Python that will print 'Hello World'. Only return the Python code."
            }
        ],
        stop=[],
        stream=False,
        stream_options={
            "include_usage": True,
            "continuous_usage_stats": True
        },
        top_p=1,
        max_tokens=1000,
        temperature=1,
        presence_penalty=0,
        frequency_penalty=0
    )
    return (response,)


@app.cell
def _(response):
    type(response)
    return


@app.cell
def _(response):
    response.choices[0].message.content
    return


@app.cell
def _(response):
    response.model
    return


@app.cell
def _(mo):
    mo.md(r"""## Code used to collect the response from a stream""")
    return


@app.function
def get_chunks_as_strings(response):
    chunks = []
    for chunk in response:
        if chunk.choices and chunk.choices[0].delta.content is not None:
            chunks.append(chunk.choices[0].delta.content)
    return chunks


@app.cell
def _():
    #chunks = get_chunks_as_strings(response)
    #len(chunks)
    return


@app.cell
def _():
    #response_as_text = " ".join(chunks)
    #response_as_text
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
