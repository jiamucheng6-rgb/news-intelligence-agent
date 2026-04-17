from main import run_news_pipeline


def run_news_pipeline_tool() -> list[dict]:
    """
    Tool entrypoint for running the news pipeline.
    """
    return run_news_pipeline()
