""" This is the main brain which receive the inputs,process them, then output a structured output containing the blog, the post, and the tweets."""
# create the first function whose work is to accepts a topic.

from openai import OpenAI, api_key

from dotenv import  load_dotenv

import os

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError ("No key found in the .env file")

print("found..")

client = OpenAI(api_key=api_key)



model = "grok-4.7"

# we start by validating the input from the user if its a valid topic.


def validate_topic(topic:str)->str:
    if not topic:# or topic == None:
        raise ValueError("topic can't be empty")


    topic = topic.strip()


    if len(topic) <3:
        raise ValueError("Topic is too short")

    return topic





# Then we generate the blog

def generate_blog(topic: str)->str:

    response = client.responses.create(
        model=model,
        input=f"""Write a high quality blog post about:
{topic}
Include:
-A strong title.
-Introduction.
-Clear section with headlings.
-practical information.
-Conclusion.
"""
    )
    return response.output_text

#Then generate tweets.

def generate_tweets(topic:str) ->str:

    """Give a well detailed 5 tweets about the topic"""

    response = client.responses.create(
        model=model,
        input=f"""Create exactly 5 engaging tweets about:
{topic}
return only the 5 tweets, numbered 1 to 5."""
    )

    lines = response.output_text.splitliness("\n")

    tweets = [
        line.strip()
        for line in lines

        if lines.strip()
    ]

    return tweets[:5]


# then create a function nto generate linkedin post

def generate_linkedin(topic:str)->str:
    """Generate a well structured post to post on linkedin"""

    response = client.response.create(
        model=model,
        input=f"""
Write one and well professional linkedin  post about {topic}
make it informative, practical,engage, and suitable for a business audience."""
    )
    return response.output_text


# Then connect the whole pipeline.

def content_pipeline(topic: str) ->str:
    validate = validate_topic(topic)
    blog = generate_blog(topic)
    tweets = generate_tweets(topic)
    linkedin = generate_linkedin(topic)

    return {
        "topic": topic,
        "blog": blog,
        "tweets": tweets,
        "linkedin": linkedin
    } # all the output is then taken back to the flask.



if __name__ == "__main__":
    x=content_pipeline("AI automation for small kenyan businesses")
    print(x)






























