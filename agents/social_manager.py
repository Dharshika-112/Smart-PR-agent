from utils.llm import call_llm

def generate_social_posts(analysis):
    linkedin_prompt = f"""
    Create a LinkedIn post for this project:
    {analysis}
    """

    twitter_prompt = f"""
    Create a Twitter thread (5 tweets):
    {analysis}
    """

    return {
        "linkedin": call_llm(linkedin_prompt),
        "twitter": call_llm(twitter_prompt)
    }