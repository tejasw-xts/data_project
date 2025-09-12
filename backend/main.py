from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordRequestForm
from db import get_conn
# from auth import create_access_token, get_current_user
# from utils.crypto_utils import decrypt, mask_name, mask_email, mask_phone, mask_company_name
from utils.crypto_utils import decrypt 


app = FastAPI()

origins = ["http://localhost:3000"]  # React dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------- LOGIN -----------------
# @app.post("/login")
# def login(form_data: OAuth2PasswordRequestForm = Depends()):
#     username = form_data.username
#     password = form_data.password

#     conn = get_conn()
#     cursor = conn.cursor(dictionary=True)
#     cursor.execute("SELECT * FROM users WHERE username=%s AND password_hash=%s", (username, password))
#     user = cursor.fetchone()
#     cursor.close()
#     conn.close()

#     if not user:
#         raise HTTPException(status_code=400, detail="Invalid credentials")

#     token = create_access_token({"sub": user["username"], "role": user["role"]})
#     return {"access_token": token, "token_type": "bearer", "role": user["role"]}


# ----------------- DASHBOARD WELCOME -----------------
# @app.get("/dashboard")
# def dashboard(user=Depends(get_current_user)):
#     return {"message": f"Welcome {user['sub']}, role: {user['role']}"}


# ----------------- LEADS -----------------
@app.get("/leads")
def get_leads(
    decrypted: int = Query(1),  # default=1 → always send decrypted initially
):
    conn = get_conn()
    cursor = conn.cursor(dictionary=True)

    response = {}

    # ------------------ Table 1 ------------------
    cursor.execute("SELECT * FROM tbltemp_dncleads_tracker LIMIT 5")
    rows1 = cursor.fetchall()
    tbl1 = []
    for row in rows1:
        if decrypted:
            tbl1.append({
                "id": row["Id"],
                "first_name": decrypt(row.get("First_Name")),
                "last_name": decrypt(row.get("Last_Name")),
                "email": decrypt(row.get("email_address")),
                "phone": decrypt(row.get("PhoneNo")),
                "company": decrypt(row.get("Company")),
                "campaign": decrypt(row.get("Campaign")),
                "domain": decrypt(row.get("Domain")),
                "followed_by": decrypt(row.get("Followed_By")),
                "date": decrypt(row.get("Date")),
            })
        else:
            tbl1.append(row)
    response["tbltemp_dncleads_tracker"] = tbl1

    # ------------------ Table 2 ------------------
    cursor.execute("SELECT * FROM tblsmtpaudit_details_tracker_v3 LIMIT 5")
    rows2 = cursor.fetchall()
    response["tblsmtpaudit_details_tracker_v3"] = rows2

    # ------------------ Table 3 ------------------
    cursor.execute("SELECT * FROM tblsmtpaudit_details_v3 LIMIT 5")
    rows3 = cursor.fetchall()
    response["tblsmtpaudit_details_v3"] = rows3

    # ------------------ Table 4 ------------------
    cursor.execute("SELECT * FROM tblleads_masterlist_tracker LIMIT 5")
    rows4 = cursor.fetchall()
    response["tblleads_masterlist_tracker"] = rows4

    cursor.close()
    conn.close()

    return response


    # Decrypted versions
    # first_name_dec   = decrypt(first_name_enc)
    # last_name_dec    = decrypt(last_name_enc)
    # email_dec        = decrypt(email_enc)
    # phone_dec        = decrypt(phone_enc)
    # company_dec      = decrypt(company_enc)
    # campaign_dec     = decrypt(campaign_enc)
    # domain_dec       = decrypt(domain_enc)
    # followed_by_dec  = decrypt(followed_by_enc)
    # uploaded_by_dec  = decrypt(uploaded_by_enc)
    # uploaded_dt_dec  = decrypt(uploaded_dt_enc)
    # date_dec         = decrypt(date_enc)

    # Agent → always masked
    # if role == "agent":
    #     if decrypted:
    #         lead_data = {
    #             "id": lead["Id"],
    #             "campaign": campaign_dec,
    #             "date": date_dec,
    #             "phone": phone_dec,
    #             "last_name": last_name_dec,
    #             "company": company_dec,
    #             "first_name": first_name_dec,
    #             "email": email_dec,
    #             "domain": domain_dec,
    #             "followed_by": followed_by_dec,
    #             "uploaded_by": uploaded_by_dec,
    #             "uploaded_dt": uploaded_dt_dec,
    #         }
    #     else:
    #         lead_data = {
    #             "id": lead["Id"],
    #             "campaign": (campaign_dec),
    #             "date": (date_dec),
    #             "phone": mask_phone(phone_dec),
    #             "last_name": (last_name_dec),
    #             "company": mask_company_name(company_dec),
    #             "first_name": mask_name(first_name_dec),
    #             "email": mask_email(email_dec),
    #             "domain": (domain_dec),
    #             "followed_by": (followed_by_dec),
    #             "uploaded_by": (uploaded_by_dec),
    #             "uploaded_dt": (uploaded_dt_dec),
    #         }

    # # Admin → decrypted toggle
    # elif role == "admin":
    #     if decrypted:
    #         lead_data = {
    #             "id": lead["Id"],
    #             "campaign": campaign_dec,
    #             "date": date_dec,
    #             "phone": phone_dec,
    #             "last_name": last_name_dec,
    #             "company": company_dec,
    #             "first_name": first_name_dec,
    #             "email": email_dec,
    #             "domain": domain_dec,
    #             "followed_by": followed_by_dec,
    #             "uploaded_by": uploaded_by_dec,
    #             "uploaded_dt": uploaded_dt_dec,
    #         }
    #     else:
    #         lead_data = {
    #             "id": lead["Id"],
    #             "campaign": campaign_dec,  # plain
    #             "date": date_dec,          # plain
    #             "phone": mask_phone(phone_dec),
    #             "last_name": mask_text(last_name_dec),
    #             "company": mask_company_name(company_dec),
    #             "first_name": mask_name(first_name_dec),
    #             "email": mask_email(email_dec),
    #             "domain": mask_text(domain_dec),
    #             "followed_by": mask_text(followed_by_dec),
    #             "uploaded_by": mask_text(uploaded_by_dec),
    #             "uploaded_dt": mask_text(uploaded_dt_dec),
    #         }

    # # Superadmin → always decrypted
    # else:
        # lead_data = {
        #     "id": lead["Id"],
        #     "campaign": campaign_enc,
        #     "date": date_enc,
        #     "phone": phone_enc,
        #     "last_name": last_name_enc,
        #     "company": company_enc,
        #     "first_name": first_name_enc,
        #     "email": email_enc,
        #     "domain": domain_enc,
        #     "followed_by": followed_by_enc,
        #     "uploaded_by": uploaded_by_enc,
        #     "uploaded_dt": uploaded_dt_enc,
        # }

        # response.append(lead_data)

  
