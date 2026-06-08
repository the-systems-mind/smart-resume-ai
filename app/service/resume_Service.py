from app.utils.file_router import extract_text_from_file 

from app.services.llm_service import analyze_resume_with_llm 

async def process_resume(file): 
    # Step 1: Extract text 
    text = await extract_text_from_file(file) 

    # Step 2: Analyze using LLM 
    result = analyze_resume_with_llm(text) 
    
    return result 