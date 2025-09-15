from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from db import get_conn
from utils.crypto_utils import decrypt_value, encrypt_value  # import both

app = FastAPI()

origins = ["http://localhost:3000"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/leads")
def get_leads(
    role: str = Query("super_admin"),  # passed by frontend
    decrypted: int = Query(0)          # 0 = encrypted view, 1 = decrypt allowed columns
):
    conn = get_conn()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tbltemp_dncleads_tracker LIMIT 5")
    rows = cursor.fetchall()

    result = []
    for row in rows:
        if decrypted:
            # decrypt allowed columns based on role
            result.append(mask_row_by_role(row, role))
        else:
            # always encrypted view
            result.append({
                "id": row["Id"],
                "first_name": row.get("First_Name"),
                "last_name": row.get("Last_Name"),
                "email": row.get("email_address"),
                "phone": row.get("PhoneNo"),
                "company": row.get("Company"),
                "campaign": row.get("Campaign"),
                "domain": row.get("Domain"),
                "followed_by": row.get("Followed_By"),
                "date": row.get("Date"),
            })
    cursor.close()
    conn.close()

    return {"tbltemp_dncleads_tracker": result}

def mask_row_by_role(row: dict, role: str) -> dict:
    """
    Return a row where columns are decrypted/masked based on role.
    """
    decrypted_row = {}

    # always include ID raw
    decrypted_row["id"] = row["Id"]

    # role-based decryption
    if role == "super_admin":
        # decrypt everything
        decrypted_row["first_name"] = decrypt_value(row.get("First_Name"))
        decrypted_row["last_name"] = decrypt_value(row.get("Last_Name"))
        decrypted_row["email"] = decrypt_value(row.get("email_address"))
        decrypted_row["phone"] = decrypt_value(row.get("PhoneNo"))
        decrypted_row["company"] = (row.get("Company"))
        decrypted_row["campaign"] = (row.get("Campaign"))
        decrypted_row["domain"] = (row.get("Domain"))
        decrypted_row["followed_by"] = (row.get("Followed_By"))
        decrypted_row["date"] = (row.get("Date"))

    elif role == "admin":
        # only first and last name decrypted; rest stays encrypted
        decrypted_row["first_name"] = decrypt_value(row.get("First_Name"))
        decrypted_row["last_name"] = decrypt_value(row.get("Last_Name"))
        # leave others as stored
        decrypted_row["email"] = row.get("email_address")
        decrypted_row["phone"] = row.get("PhoneNo")
        decrypted_row["company"] = row.get("Company")
        decrypted_row["campaign"] = row.get("Campaign")
        decrypted_row["domain"] = row.get("Domain")
        decrypted_row["followed_by"] = row.get("Followed_By")
        decrypted_row["date"] = row.get("Date")

    else:  # agent
        # return everything encrypted (raw)
        decrypted_row["first_name"] = row.get("First_Name")
        decrypted_row["last_name"] = row.get("Last_Name")
        decrypted_row["email"] = row.get("email_address")
        decrypted_row["phone"] = row.get("PhoneNo")
        decrypted_row["company"] = row.get("Company")
        decrypted_row["campaign"] = row.get("Campaign")
        decrypted_row["domain"] = row.get("Domain")
        decrypted_row["followed_by"] = row.get("Followed_By")
        decrypted_row["date"] = row.get("Date")

    return decrypted_row


# # ----------------- LEADS -----------------
# @app.get("/leads")
# def get_leads(
#     decrypted: int = Query(1),  # default=1 → always send decrypted initially
# ):
#     conn = get_conn()
#     cursor = conn.cursor(dictionary=True)

#     response = {}

#     # ------------------ Table 1 ------------------
#     cursor.execute("SELECT * FROM tbltemp_dncleads_tracker LIMIT 5")
#     rows1 = cursor.fetchall()
#     tbl1 = []
#     for row in rows1:
#         if decrypted:
#             tbl1.append({
#                 "id": row["Id"],
#                 "first_name": decrypt(row.get("First_Name")),
#                 "last_name": decrypt(row.get("Last_Name")),
#                 "email": decrypt(row.get("email_address")),
#                 "phone": decrypt(row.get("PhoneNo")),
#                 "company": decrypt(row.get("Company")),
#                 "campaign": decrypt(row.get("Campaign")),
#                 "domain": decrypt(row.get("Domain")),
#                 "followed_by": decrypt(row.get("Followed_By")),
#                 "date": decrypt(row.get("Date")),
#             })
#         else:
#             tbl1.append(row)
#     response["tbltemp_dncleads_tracker"] = tbl1

#     # ------------------ Table 2 ------------------
#     cursor.execute("SELECT * FROM tblsmtpaudit_details_tracker_v3 LIMIT 5")
#     rows2 = cursor.fetchall()
#     response["tblsmtpaudit_details_tracker_v3"] = rows2

#     # ------------------ Table 3 ------------------
#     cursor.execute("SELECT * FROM tblsmtpaudit_details_v3 LIMIT 5")
#     rows3 = cursor.fetchall()
#     response["tblsmtpaudit_details_v3"] = rows3

#     # ------------------ Table 4 ------------------
#     cursor.execute("SELECT * FROM tblleads_masterlist_tracker LIMIT 5")
#     rows4 = cursor.fetchall()
#     response["tblleads_masterlist_tracker"] = rows4

#     cursor.close()
#     conn.close()

#     return response
