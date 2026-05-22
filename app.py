import streamlit as st
from FSM import CoffeeFSM


st.set_page_config(
    page_title="Logic Coffee Bot",
    page_icon="☕",
    layout="wide"
)


if "fsm" not in st.session_state:
    st.session_state.fsm = CoffeeFSM()

if "history" not in st.session_state:
    st.session_state.history = [
        {
            "role": "assistant",
            "content": "Halo! Mau pesan apa hari ini? Ketik **menu** untuk melihat daftar menu."
        }
    ]


st.title("☕ Logic Coffee Shop")

tab1, tab2 = st.tabs(["💬 Chat Pemesanan", "📋 Daftar Menu"])


with tab1:
    col_chat, col_cart = st.columns([2, 1])

    with col_chat:
        st.subheader("Chat dengan Bot")

        for msg in st.session_state.history:
            with st.chat_message(msg["role"]):
                st.write(msg["content"])

        prompt = st.chat_input("Contoh: Pesan 2 kopi dan 1 teh...")

        if prompt:
            st.session_state.history.append(
                {"role": "user", "content": prompt}
            )

            bot_reply = st.session_state.fsm.process_input(prompt)

            st.session_state.history.append(
                {"role": "assistant", "content": bot_reply}
            )

            st.rerun()

    with col_cart:
        st.subheader("🛒 Keranjang")

        cart = st.session_state.fsm.cart

        if cart:
            total = 0

            for order in cart:
                subtotal = order["qty"] * order["price"]
                total += subtotal

                st.write(
                    f"{order['emoji']} **{order['qty']}x {order['item'].title()}**"
                )
                st.caption(f"Rp {subtotal:,}")

            st.divider()
            st.metric("Total", f"Rp {total:,}")

            if st.button("Kosongkan Keranjang"):
                st.session_state.fsm.reset()
                st.session_state.history.append(
                    {
                        "role": "assistant",
                        "content": "Keranjang berhasil dikosongkan."
                    }
                )
                st.rerun()
        else:
            st.info("Keranjang masih kosong.")


with tab2:
    st.subheader("Daftar Menu Kami")
    st.caption("Silakan pilih menu favorit Anda.")

    menu = st.session_state.fsm.bot.menu_data
    cols = st.columns(2)

    for i, (item, info) in enumerate(menu.items()):
        with cols[i % 2]:
            st.markdown(f"### {info['emoji']} {item.title()}")
            st.caption(info["desc"])
            st.info(f"Rp {info['price']:,}")