import streamlit as st
from datetime import time
from common import get_collection

st.set_page_config(
    layout='wide'
)

st.markdown(
    """
    <style>
    div[data-testid="stPills"] {
        max-width: 300px;
    }
    </style>
    """, unsafe_allow_html=True)


if __name__ == '__main__':
    user_collection = get_collection('users')
    documents = user_collection.find({})
    user_list = []
    for document in documents:
        user_list.append(document['username'])
    
    user_list.remove('admin')
    user_list.remove('Online-Athan')
    user_list.remove('Athan Test 2')
    user_list.remove('Ali Test 1')
    
    col = st.columns([1,10])
    with col[0]:
        st.radio(
            label='USERS',
            options=user_list,
            # width='stretch',
            key='pill_user')
    
    if st.session_state['pill_user']:
        doc = user_collection.find_one({
            'username':st.session_state['pill_user']})

        with col[1]:

            # st.checkbox(
            #     label='Show Schedules',
            #     key='show_schedules')

            website_list = doc['registered_websites']
            i=1
            for website in website_list:
                cols = st.columns([2,4,1,1])
                with cols[0]:
                    st.markdown(f"###### {website['website_name']}")
                with cols[1]:
                    st.markdown(f"###### {website['website_url']}")
                with cols[2]:
                    st.checkbox(label='Show Schedules',key=f'show_schedules{i}')
                if st.session_state[f'show_schedules{i}']:
                    with cols[3]:
                        for sched in website['scheduled_time']:
                            st.write(sched.time())
                i+=1

            
            st.write(doc)