import streamlit as st
import string
import secrets
import pyperclip

st.set_page_config(page_title='Password Generator', page_icon='🔒')

st.title('🔒 Password Generator')
st.markdown('Create strong and unique passwords with this tool!')

# Sidebar inputs
with st.sidebar:
    st.header('Settings')
    length = st.number_input('Password Length', min_value=8, max_value=32, value=12)
    use_uppercase = st.checkbox('Include Uppercase Letters')
    use_lowercase = st.checkbox('Include Lowercase Letters')
    use_numbers = st.checkbox('Include Numbers')
    use_special_chars = st.checkbox('Include Special Characters')

# Main content
if st.button('Generate Password', type='primary'):
    try:
        chars = ''
        if use_uppercase:
            chars += string.ascii_uppercase
        if use_lowercase:
            chars += string.ascii_lowercase
        if use_numbers:
            chars += string.digits
        if use_special_chars:
            chars += string.punctuation
        
        if not chars:
            st.error('Please select at least one character type')
        else:
            password = ''.join(secrets.choice(chars) for _ in range(length))
            st.write(f'Generated Password: {password}')
            if st.button('Copy to Clipboard'):
                pyperclip.copy(password)
                st.success('Password copied to clipboard')
    except Exception as e:
        st.error(f'An error occurred: {str(e)}')

# Show example
with st.expander('See example'):
    st.write('Example password: Gx#8dL4BqNM$pEa')

st.info('Remember to use a unique and strong password for each account, and consider using a password manager to securely store your passwords.')