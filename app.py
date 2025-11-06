"""
Text Helper - Streamlit App
A simple app for uploading, viewing, and editing text files
"""

import streamlit as st
from pathlib import Path
from datetime import datetime
import text_utils


def main():
    st.title("📝 Text Helper")
    st.write("Upload a .txt file to preview, transform, and optionally save it.")

    # File uploader
    uploaded_file = st.file_uploader("Choose a text file", type=None)

    if uploaded_file is not None:
        # Check file extension
        file_path = Path(uploaded_file.name)

        if file_path.suffix.lower() != '.txt':
            st.error("❌ Only .txt files are supported.")
            return

        # Read file content
        try:
            text_content = uploaded_file.read().decode('utf-8')
        except UnicodeDecodeError:
            st.error("❌ Unable to read file. Please ensure it's a valid text file.")
            return

        # Initialize session state for edited text
        if 'edited_text' not in st.session_state:
            st.session_state.edited_text = text_content

        # Reset edited text when a new file is uploaded
        if 'last_uploaded_file' not in st.session_state or st.session_state.last_uploaded_file != uploaded_file.name:
            st.session_state.edited_text = text_content
            st.session_state.last_uploaded_file = uploaded_file.name

        st.success(f"✅ File uploaded: {uploaded_file.name}")

        # Mode selector
        st.subheader("🔧 Open Mode")
        mode = st.radio(
            "Select mode:",
            options=["Read", "Append"],
            horizontal=True,
            help="Read: view and transform only. Append: add text and save."
        )

        # Preview section
        st.subheader("👀 Preview (First 20 lines)")
        preview_text = text_utils.get_preview(st.session_state.edited_text, max_lines=20)
        st.text_area("Preview", preview_text, height=200, disabled=True)

        # Stats
        st.subheader("📊 Text Statistics")
        stats = text_utils.get_text_stats(st.session_state.edited_text)
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Lines", stats['lines'])
        with col2:
            st.metric("Words", stats['words'])
        with col3:
            st.metric("Characters", stats['characters'])

        # String operations
        st.subheader("🛠️ String Tools")
        st.write("Apply transformations to your text:")

        col1, col2, col3 = st.columns(3)

        with col1:
            if st.button("UPPERCASE"):
                st.session_state.edited_text = text_utils.to_upper(st.session_state.edited_text)
                st.rerun()

        with col2:
            if st.button("lowercase"):
                st.session_state.edited_text = text_utils.to_lower(st.session_state.edited_text)
                st.rerun()

        with col3:
            if st.button("strip"):
                st.session_state.edited_text = text_utils.strip_text(st.session_state.edited_text)
                st.rerun()

        # Replace operation
        st.write("**Replace text:**")
        col1, col2, col3 = st.columns([2, 2, 1])
        with col1:
            old_text = st.text_input("Old text", key="old_text")
        with col2:
            new_text = st.text_input("New text", key="new_text")
        with col3:
            st.write("")  # Spacer
            st.write("")  # Spacer
            if st.button("Replace"):
                if old_text:
                    st.session_state.edited_text = text_utils.replace_text(
                        st.session_state.edited_text, old_text, new_text
                    )
                    st.rerun()
                else:
                    st.warning("Please enter text to replace.")

        # Count operation
        st.write("**Count substring:**")
        col1, col2 = st.columns([3, 1])
        with col1:
            count_substring = st.text_input("Substring to count", key="count_sub")
        with col2:
            st.write("")  # Spacer
            st.write("")  # Spacer
            if st.button("Count"):
                if count_substring:
                    count = text_utils.count_substring(st.session_state.edited_text, count_substring)
                    st.info(f"'{count_substring}' appears {count} time(s)")
                else:
                    st.warning("Please enter a substring to count.")

        # Save section (only in Append mode)
        st.subheader("💾 Save")

        if mode == "Read":
            st.info("ℹ️ Saving is disabled in Read mode.")
        else:  # Append mode
            extra_text = st.text_area(
                "Extra text to append",
                height=100,
                help="This text will be added to the end of your file"
            )

            if st.button("Save", type="primary"):
                # Prepare final text
                final_text = st.session_state.edited_text

                if extra_text:
                    final_text += "\n" + extra_text

                # Add timestamp
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                final_text += f"\nProcessed on: {timestamp}"

                # Create download button
                st.download_button(
                    label="📥 Download edited file",
                    data=final_text,
                    file_name=f"edited_{uploaded_file.name}",
                    mime="text/plain"
                )

                st.success("✅ File ready for download!")

        # Reset button
        st.divider()
        if st.button("🔄 Reset to original"):
            st.session_state.edited_text = text_content
            st.rerun()

    else:
        st.info("👆 Please upload a .txt file to get started.")


if __name__ == "__main__":
    main()