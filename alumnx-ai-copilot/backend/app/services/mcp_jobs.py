import json
from ..config import settings

async def search_jobs(query: str="", resume_text: str=""):
    """Searches Alumnx Jobs through the participant's private MCP endpoint.
    Reads the server's tool schema so parameter names are not guessed.
    Never invokes post_job and never exposes the private URL to the browser.
    """
    if not settings.alumnx_mcp_url:
        return {"connected":False,"message":"Add ALUMNX_MCP_URL to backend/.env to enable live job search.","jobs":[]}
    try:
        from mcp import ClientSession
        from mcp.client.streamable_http import streamable_http_client
        async with streamable_http_client(settings.alumnx_mcp_url) as (read, write, _):
            async with ClientSession(read, write) as session:
                await session.initialize()
                listed=await session.list_tools()
                tools={t.name:t for t in listed.tools}
                tool_name="search_jobs_by_resume" if resume_text else "search_jobs_by_keyword"
                if tool_name not in tools:
                    return {"connected":True,"message":f"MCP connected, but required tool {tool_name} was not found.","available_tools":list(tools),"jobs":[]}
                schema=getattr(tools[tool_name],"inputSchema",{}) or {}
                properties=schema.get("properties",{})
                args={}
                for key in properties:
                    low=key.lower()
                    if resume_text and any(word in low for word in ("resume","cv","profile","text","content")):
                        args[key]=resume_text
                    elif not resume_text and any(word in low for word in ("keyword","query","search","term")):
                        args[key]=query
                required=schema.get("required",[]) or []
                for key in required:
                    if key not in args:
                        args[key]=resume_text if resume_text else query
                result=await session.call_tool(tool_name,args)
                structured=getattr(result,"structuredContent",None)
                texts=[item.text for item in (getattr(result,"content",[]) or []) if hasattr(item,"text")]
                raw=structured if structured is not None else "\n".join(texts)
                if isinstance(raw,(dict,list)):
                    raw_text=json.dumps(raw,ensure_ascii=False)
                else:
                    raw_text=str(raw)
                return {"connected":True,"tool":tool_name,"raw_result":raw_text,"jobs":raw if isinstance(raw,list) else [],"message":"Live MCP search completed. Review the returned portal data."}
    except Exception as exc:
        return {"connected":False,"message":f"MCP request failed: {type(exc).__name__}. Check your personal MCP URL and server access.","jobs":[]}
