import streamlit as st

st.header("👩‍⚕️ Nurse Approval Dashboard")

batches = st.session_state.get("triage_batches", [])
current_batch = st.session_state.get("current_batch", [])

if not batches and not current_batch:
    st.warning("No patients waiting for approval.")
    st.stop()

doctor = st.selectbox(
    "Assign Doctor",
    ["Dr. Sharma", "Dr. Mehta", "Dr. Rao"]
)

queue_number = 1

# 🔒 Locked batches (cannot change order)
for batch_idx, batch in enumerate(batches):
    st.subheader(f"Batch {batch_idx + 1} (Locked)")

    for patient in batch:
        st.write(
            f"Queue {queue_number} | "
            f"{patient['name']} | "
            f"Risk: {patient['risk_score']} | "
            f"{patient['condition']}"
        )
        queue_number += 1

# 🔁 Current batch (still reorderable)
if current_batch:
    st.subheader("Current Batch (Reorderable)")

    for patient in current_batch:
        st.write(
            f"Queue {queue_number} | "
            f"{patient['name']} | "
            f"Risk: {patient['risk_score']} | "
            f"{patient['condition']}"
        )
        queue_number += 1