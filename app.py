import asyncio, os
import streamlit as st
from tools import extract, retrieve, calculate_roi, reports
st.set_page_config(page_title='EnterpriseIQ',page_icon='📊',layout='wide')
st.title('EnterpriseIQ | Company Intelligence Agent')
st.caption('Document-grounded research · MCP tools · Financial scenarios')
with st.sidebar:
    mode=st.selectbox('AI provider',['Offline search (no LLM)','OpenAI','Ollama (local)'])
    model=st.text_input('Model', 'gpt-4o-mini' if mode=='OpenAI' else 'qwen2.5:7b',key=mode)
    key=st.text_input('OpenAI API key',type='password',value=os.getenv('OPENAI_API_KEY','')) if mode=='OpenAI' else 'ollama'
    url=st.text_input('Ollama endpoint','http://localhost:11434/v1') if mode=='Ollama (local)' else None
    uploads=st.file_uploader('Company documents',type=['pdf','docx','txt','csv','xlsx'],accept_multiple_files=True)
    sample=st.checkbox('Include fictional sample company',value=not bool(uploads))
docs=[]
if sample: docs.append(('Fictional demo profile','Demo Company is a fictional software business with 250 employees. Its illustrative business priorities are workflow automation and reducing manual reporting. No real financial results are available.'))
for f in uploads:
    try:
        if f.size>20*1024*1024: raise ValueError('Maximum 20 MB per file')
        docs.extend(extract(f.name,f.getvalue()))
    except Exception as e: st.warning(f'{f.name}: {e}')
st.caption(f'{len(docs)} document sections loaded. Cloud mode sends retrieved excerpts to the selected model provider.')
a,b=st.tabs(['Research agent','ROI & reports'])
with a:
    question=st.text_area('Ask about your company documents',placeholder='Summarize the company priorities and cite sources.')
    if st.button('Analyze',type='primary') and question.strip():
        with st.spinner('Analyzing...'):
            try:
                if mode=='Offline search (no LLM)':
                    hits=retrieve(question,docs); answer='\n\n'.join(f'**{h["source"]}**\n\n{h["text"]}' for h in hits) or 'No matching evidence found.'; trace=[]
                else:
                    if not key: raise ValueError('Enter your OpenAI API key')
                    from agent import run_agent
                    answer,trace=asyncio.run(run_agent(question,docs,model,key,url))
                st.session_state['answer']=answer; st.session_state['trace']=trace
            except Exception as e: st.error(f'Analysis failed: {e}')
    if 'answer' in st.session_state:
        st.markdown(st.session_state['answer']);
        with st.expander('MCP tool execution trace'): st.json(st.session_state['trace'])
with b:
    company=st.text_input('Company name','Demo Company'); c,d=st.columns(2)
    cost=c.number_input('Investment cost ($)',min_value=0.01,value=10000.0); benefit=d.number_input('Annual benefit ($)',min_value=0.0,value=15000.0)
    r=calculate_roi(cost,benefit); c.metric('Scenario ROI',f'{r["roi_pct"]}%'); d.metric('Net benefit',f'${r["net_benefit"]:,.2f}')
    summary=st.text_area('Report narrative',value=st.session_state.get('answer','Illustrative scenario; not verified company data.'))
    word,excel=reports(company,summary,cost,benefit)
    st.download_button('Download Word report',word,'proposal.docx'); st.download_button('Download Excel model',excel,'financial.xlsx')
