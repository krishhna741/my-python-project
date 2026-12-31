
import streamlit as st
from pathlib import Path

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="FileFlow | File Manager",
    page_icon="📁",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

    .stApp {
        background-color: #f8fafc;
    }

    .block-container {
        max-width: 1400px;
        padding: 2rem 3rem;
    }

    .main-title {
        font-size: 34px;
        font-weight: 800;
        color: #172554;
        margin-bottom: 5px;
    }

    .sub-title {
        font-size: 15px;
        color: #64748b;
        margin-bottom: 25px;
    }

    /* Dashboard Metrics */

    div[data-testid="stMetric"] {
        background-color: white;
        padding: 22px;
        border-radius: 14px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 3px 12px rgba(0,0,0,0.04);
    }

    div[data-testid="stMetricLabel"] {
        font-weight: 600;
        color: #475569;
    }

    div[data-testid="stMetricValue"] {
        color: #1e293b;
        font-weight: 800;
    }

    /* Buttons */

    .stButton button {
        width: 100%;
        min-height: 45px;
        border-radius: 10px;
        font-weight: 600;
        border: none;
    }

    /* Containers */

    div[data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 12px;
        border-color: #e2e8f0;
    }

    /* Sidebar */

    section[data-testid="stSidebar"] {
        background-color: #111827;
    }

    section[data-testid="stSidebar"] * {
        color: #f8fafc;
    }

    section[data-testid="stSidebar"] div[data-testid="stRadio"] label {
        background-color: transparent;
        padding: 5px;
        border-radius: 8px;
    }

    /* Input Fields */

    .stTextInput input,
    .stTextArea textarea {
        border-radius: 9px;
    }

    /* Responsive Layout */

    @media (max-width: 768px) {

        .block-container {
            padding: 1rem;
        }

        .main-title {
            font-size: 25px;
        }

    }

</style>
""", unsafe_allow_html=True)


# ==================================================
# FILE DIRECTORY
# ==================================================

BASE_DIR = Path("managed_files")
BASE_DIR.mkdir(exist_ok=True)


# ==================================================
# FILE HANDLING FUNCTIONS
# ==================================================

def get_file_path(name):

    name = name.strip()

    if not name:
        raise ValueError("File name cannot be empty.")

    if Path(name).name != name or name in (".", ".."):
        raise ValueError("Please enter a valid file name.")

    path = (BASE_DIR / name).resolve()

    if path.parent != BASE_DIR.resolve():
        raise ValueError("Invalid file path.")

    return path


def get_files():

    return sorted(
        [
            file for file in BASE_DIR.iterdir()
            if file.is_file()
        ],
        key=lambda x: x.name.lower()
    )


# ==================================================
# SIDEBAR NAVIGATION
# ==================================================

if "page" not in st.session_state:

    st.session_state.page = "🏠 Dashboard"


st.sidebar.markdown("# 📁 FileFlow")

st.sidebar.caption(
    "Smart File Management System"
)

st.sidebar.divider()

st.sidebar.markdown("### Navigation")

st.sidebar.radio(
    "Select Page",
    [
        "🏠 Dashboard",
        "➕ Create File",
        "📖 Read File",
        "✏️ Update File",
        "🗑️ Delete File",
        "📂 File Explorer"
    ],
    key="page",
    label_visibility="collapsed"
)

st.sidebar.divider()

st.sidebar.markdown(
    """
    **Technology Stack**

    🐍 Python

    🎨 Streamlit

    📁 pathlib
    """
)

st.sidebar.divider()

st.sidebar.caption(
    "Made with ❤️ using Python"
)

page = st.session_state.page


# ==================================================
# DASHBOARD
# ==================================================

if page == "🏠 Dashboard":

    st.markdown(
        '<div class="main-title">'
        '📁 File Management Dashboard'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-title">'
        'Manage, organize and control your files in one place.'
        '</div>',
        unsafe_allow_html=True
    )

    files = get_files()

    total_files = len(files)

    total_size = sum(
        file.stat().st_size for file in files
    )

    text_files = sum(
        file.suffix.lower() == ".txt"
        for file in files
    )

    # Dashboard Statistics

    st.markdown("### 📊 Overview")

    col1, col2, col3 = st.columns(
        3,
        gap="medium"
    )

    with col1:

        st.metric(
            "📁 Total Files",
            total_files
        )

    with col2:

        st.metric(
            "💾 Storage Used",
            f"{total_size / 1024:.2f} KB"
        )

    with col3:

        st.metric(
            "📄 Text Files",
            text_files
        )

    st.write("")

    # Quick Actions

    st.markdown("### ⚡ Quick Actions")

    col1, col2 = st.columns(2, gap="medium")

    with col1:

        if st.button(
            "➕ Create New File",
            use_container_width=True
        ):

            st.session_state.page = "➕ Create File"
            st.rerun()

        if st.button(
            "📖 Read File",
            use_container_width=True
        ):

            st.session_state.page = "📖 Read File"
            st.rerun()

    with col2:

        if st.button(
            "✏️ Update File",
            use_container_width=True
        ):

            st.session_state.page = "✏️ Update File"
            st.rerun()

        if st.button(
            "🗑️ Delete File",
            use_container_width=True
        ):

            st.session_state.page = "🗑️ Delete File"
            st.rerun()

    st.write("")

    # Recent Files

    st.markdown("### 🗂️ Recent Files")

    if files:

        for file in files[-5:][::-1]:

            with st.container(border=True):

                col1, col2, col3 = st.columns(
                    [3, 2, 1]
                )

                with col1:

                    st.write(
                        f"📄 **{file.name}**"
                    )

                with col2:

                    st.caption(
                        f"Size: {file.stat().st_size} bytes"
                    )

                with col3:

                    st.caption("Available")

    else:

        st.info(
            "Your workspace is empty. "
            "Create your first file to get started!"
        )


# ==================================================
# CREATE FILE
# ==================================================

elif page == "➕ Create File":

    st.markdown("## ➕ Create New File")

    st.caption(
        "Create a new file and add your content."
    )

    with st.container(border=True):

        filename = st.text_input(
            "File Name",
            placeholder="example.txt"
        )

        content = st.text_area(
            "Write Your Content",
            height=200,
            placeholder="Start writing here..."
        )

        if st.button(
            "Create File",
            type="primary"
        ):

            try:

                path = get_file_path(filename)

                if path.exists():

                    st.warning(
                        "File already exists!"
                    )

                else:

                    path.write_text(
                        content,
                        encoding="utf-8"
                    )

                    st.success(
                        f"{filename} created successfully!"
                    )

            except Exception as e:

                st.error(str(e))


# ==================================================
# READ FILE
# ==================================================

elif page == "📖 Read File":

    st.markdown("## 📖 Read File")

    st.caption(
        "View the contents of your existing files."
    )

    files = get_files()

    if files:

        selected = st.selectbox(
            "Select File",
            [file.name for file in files]
        )

        if st.button(
            "Read File",
            type="primary"
        ):

            try:

                path = get_file_path(selected)

                content = path.read_text(
                    encoding="utf-8"
                )

                st.success(
                    "File loaded successfully!"
                )

                st.text_area(
                    "File Content",
                    value=content,
                    height=300,
                    disabled=True
                )

            except Exception as e:

                st.error(str(e))

    else:

        st.info(
            "No files available to read."
        )


# ==================================================
# UPDATE FILE
# ==================================================

elif page == "✏️ Update File":

    st.markdown("## ✏️ Update File")

    st.caption(
        "Rename, append or overwrite your files."
    )

    files = get_files()

    if files:

        selected = st.selectbox(
            "Select File",
            [file.name for file in files]
        )

        operation = st.radio(
            "Choose Operation",
            [
                "Rename File",
                "Append Content",
                "Overwrite Content"
            ],
            horizontal=True
        )

        st.divider()

        # Rename

        if operation == "Rename File":

            st.markdown("### 🔄 Rename File")

            new_name = st.text_input(
                "Enter New File Name",
                placeholder="new_name.txt"
            )

            if st.button(
                "Rename File",
                type="primary"
            ):

                try:

                    old_path = get_file_path(selected)
                    new_path = get_file_path(new_name)

                    if new_path.exists():

                        st.warning(
                            "New file name already exists."
                        )

                    else:

                        old_path.rename(new_path)

                        st.success(
                            "File renamed successfully!"
                        )

                        st.rerun()

                except Exception as e:

                    st.error(str(e))

        # Append

        elif operation == "Append Content":

            st.markdown("### ➕ Append Content")

            content = st.text_area(
                "Enter Content to Append",
                height=180,
                placeholder="Write additional content..."
            )

            if st.button(
                "Append Content",
                type="primary"
            ):

                try:

                    path = get_file_path(selected)

                    if content:

                        with path.open(
                            "a",
                            encoding="utf-8"
                        ) as file:

                            if path.stat().st_size > 0:
                                file.write("\n")

                            file.write(content)

                        st.success(
                            "Content appended successfully!"
                        )

                    else:

                        st.warning(
                            "Please enter some content."
                        )

                except Exception as e:

                    st.error(str(e))

        # Overwrite

        elif operation == "Overwrite Content":

            st.markdown("### ✍️ Overwrite Content")

            content = st.text_area(
                "Enter New Content",
                height=180,
                placeholder="Write replacement content..."
            )

            if st.button(
                "Overwrite File",
                type="primary"
            ):

                try:

                    path = get_file_path(selected)

                    path.write_text(
                        content,
                        encoding="utf-8"
                    )

                    st.success(
                        "File overwritten successfully!"
                    )

                except Exception as e:

                    st.error(str(e))

    else:

        st.info(
            "No files available to update."
        )


# ==================================================
# DELETE FILE
# ==================================================

elif page == "🗑️ Delete File":

    st.markdown("## 🗑️ Delete File")

    st.caption(
        "Remove unwanted files from your workspace."
    )

    files = get_files()

    if files:

        selected = st.selectbox(
            "Select File to Delete",
            [file.name for file in files]
        )

        st.warning(
            "⚠️ Deleting a file is permanent. "
            "Make sure you select the correct file."
        )

        confirm = st.checkbox(
            "I understand that this action cannot be undone."
        )

        if st.button(
            "🗑️ Delete File",
            type="primary",
            disabled=not confirm
        ):

            try:

                path = get_file_path(selected)

                path.unlink()

                st.success(
                    "File deleted successfully!"
                )

                st.rerun()

            except Exception as e:

                st.error(str(e))

    else:

        st.info(
            "No files available to delete."
        )


# ==================================================
# FILE EXPLORER
# ==================================================

elif page == "📂 File Explorer":

    st.markdown("## 📂 File Explorer")

    st.caption(
        "Explore and search all files in your workspace."
    )

    files = get_files()

    if files:

        search = st.text_input(
            "🔍 Search Files",
            placeholder="Search by file name..."
        )

        filtered = [
            file for file in files
            if search.lower() in file.name.lower()
        ]

        st.write(
            f"Showing {len(filtered)} of {len(files)} files"
        )

        st.divider()

        if filtered:

            for file in filtered:

                with st.container(border=True):

                    col1, col2, col3 = st.columns(
                        [3, 1, 1]
                    )

                    with col1:

                        st.write(
                            f"📄 **{file.name}**"
                        )

                    with col2:

                        st.write(
                            f"{file.stat().st_size} bytes"
                        )

                    with col3:

                        st.caption(
                            file.suffix or "No extension"
                        )

        else:

            st.warning(
                "No matching files found."
            )

    else:

        st.info(
            "Your workspace is empty."
        )


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        color:#94a3b8;
        padding:15px;
        font-size:14px;
    ">
        Made with ❤️ using Python & Streamlit
        <br><br>
        <b>FileFlow</b> - Smart File Management System
    </div>
    """,
    unsafe_allow_html=True
)
