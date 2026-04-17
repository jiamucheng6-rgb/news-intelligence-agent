from agent_app import run_news_pipeline_tool


results = run_news_pipeline_tool()

print("Results count:", len(results))

if results:
    print("First result:", results[0])
