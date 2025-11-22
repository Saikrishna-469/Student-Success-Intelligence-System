import streamlit as st

# Simple in-memory credentials for demo. In production replace with secure auth.
_USERS = {
    'advisor1': 'password123',
    'admin': 'adminpass'
}


def render(navigate_to):
    st.markdown("""
    <div style='display:flex; align-items:center; gap:10px;'>
        <h2 style='color:#002855; margin:0;'>🔐 Sign In</h2>
        <small style='color:#666;'>Enter your advisor credentials to continue</small>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        username = st.text_input("Username", key="login_username")
        password = st.text_input("Password", type="password", key="login_password")
        if st.button("Sign in", use_container_width=True):
            if username in _USERS and _USERS[username] == password:
                st.session_state['authenticated'] = True
                st.session_state['user'] = username
                st.success("Signed in successfully")
                # redirect to home (navigate_to triggers rerun)
                navigate_to('institutional')
            else:
                st.error("Invalid credentials")

    st.markdown("---")
    st.markdown("<small>For demo: use username 'advisor1' / password 'password123'</small>", unsafe_allow_html=True)
