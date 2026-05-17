modules = ['langchain','langchain_community','langchain_chroma','chromadb','langchain_ollama']
for m in modules:
    try:
        mod = __import__(m)
        v = getattr(mod, '__version__', None)
        print(m, 'OK', v)
    except Exception as e:
        print(m, 'ERROR', type(e).__name__ + ':', e)
