def test_stack_imports():
    import mcp, langgraph
    from opentelemetry import trace
    assert trace.get_tracer('smoke') is not None

def test_package_importable():
    import quandon_refagent as m
    assert m.__version__