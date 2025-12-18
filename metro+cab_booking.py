import streamlit as st
import qrcode
from io import BytesIO
import uuid
from PIL import Image
from gtts import gTTS
import base64

#QR generation
def generate_qr(data):
    qr = qrcode.QRCode(version=1,box_size=10,border=4)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black",back_color="White")
    return img

#Streamlit UI
st.title("Metro Ticket + Cab Booking System with QR")
stations = ["Ameerpet","Erragadda","Bharath Nagar","Moosapet"]
name = st.text_input("Passenger Name")
source = st.selectbox("Source Station",stations)
destination = st.selectbox("Destination",stations)
no_tickets = st.number_input("Number of Tickets",min_value=1,value=1)

#Need of cab
st.subheader("Do you need a cab?")
cab_required = st.radio("",["No","Yes"],horizontal=True)
Pickup_location = ""
drop_location = ""
cab_charge = 0

if cab_required == "Yes":
    pickup_location = st.text_input("Enter Pickup Location")
    drop_location = st.text_input("Enter Drop Location")
    cab_charge = 100 if cab_required == "Yes" else 0
    
#price calculation
    price_per_ticket = 30
    ticket_amount = no_tickets*price_per_ticket
    total_amount = ticket_amount+cab_charge
    st.info(f"Ticket Amount:(total_amount)")

#Book Button
if st.button("Book"):
    if name.strip()=="":
        st.error("Please enter passenger name")
    elif source == destination:
            st.error("From and To stations cannot be same")
    elif cab_required == "Yes" and drop_location.strip()=="":
            st.error("Please enter drop location")
    else:
            booking_id = str(uuid.uuid4())[:8]

            qr_data = (
                f"Booking ID:{booking_id}\n"
                f"Name:{name}\n"
                f"From:{source}\n"
                f"To:{destination}\n"
                f"Tickets:{no_tickets}\n"
                f"Cab:{cab_required}\n"
                f"Drop:{drop_location if cab_required == "Yes" else 'N/A'}\n"
                f"Total Amount:{total_amount}"
                )

            qr_img = generate_qr(qr_data)
            buf = BytesIO()
            qr_img.save(buf,format="PNG")
            st.success("Booking Successfully!")

            st.subheader("Ticket Details")
            st.write(f"Booking ID:{booking_id}")
            st.write(f"Route:{source} {destination}")
            st.write(f"Tickets:{no_tickets}")

            if cab_required == "Yes":
                st.write("Cab Booked")
                st.write(f"Pickup Location:{pickup_location}")
                st.write(f"Drop Location:{drop_location}")
            else:
                st.write("Metro Ticket Only")
                st.write(f"Total Paid: {total_amount}")

            st.image(buf.getvalue(),width=250)
                

    
