from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from db import get_conn
from utils.crypto_utils import decrypt_value, encrypt_value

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
    role: str = Query("super_admin"),  # role passed by frontend
    decrypted: int = Query(0)          # 0 = encrypted, 1 = decrypt allowed
):
    conn = get_conn()
    cursor = conn.cursor(dictionary=True)

    response = {}

    # ---------------- Table 1: tbltemp_dncleads_tracker ----------------
    cursor.execute("SELECT * FROM tbltemp_dncleads_tracker LIMIT 5")
    rows1 = cursor.fetchall()
    result1 = [mask_row_by_role_leads(r, role) if decrypted else raw_leads_view(r) for r in rows1]
    response["tbltemp_dncleads_tracker"] = result1

    # ---------------- Table 2: tblsmtpaudit_details_tracker_v3 ----------------
    cursor.execute("SELECT * FROM tblsmtpaudit_details_tracker_v3 LIMIT 5")
    rows2 = cursor.fetchall()
    result2 = [mask_row_by_role_smtpaudit(r, role) if decrypted else r for r in rows2]
    response["tblsmtpaudit_details_tracker_v3"] = result2

    # ---------------- Table 3: tblsmtpaudit_details_v3 ----------------
    cursor.execute("SELECT * FROM tblsmtpaudit_details_v3 LIMIT 5")
    rows3 = cursor.fetchall()
    result3 = [mask_row_by_role_smtpaudit_v3(r, role) if decrypted else r for r in rows3]
    response["tblsmtpaudit_details_v3"] = result3

    # ---------------- Table 4: tblleads_masterlist_tracker ----------------
    cursor.execute("SELECT * FROM tblleads_masterlist_tracker LIMIT 5")
    rows4 = cursor.fetchall()
    result4 = [mask_row_by_role_masterlist(r, role) if decrypted else raw_masterlist_view(r) for r in rows4]
    response["tblleads_masterlist_tracker"] = result4

    cursor.close()
    conn.close()
    return response



# ---------------- Helper for tbltemp_dncleads_tracker ----------------
def raw_leads_view(row: dict) -> dict:
    """Return always-encrypted view"""
    return {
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
    }


def mask_row_by_role_leads(row: dict, role: str) -> dict:
    """Role-based decryption for tbltemp_dncleads_tracker"""
    decrypted_row = {"id": row["Id"]}

    if role == "super_admin":
        decrypted_row["first_name"] = decrypt_value(row.get("First_Name"))
        decrypted_row["last_name"] = decrypt_value(row.get("Last_Name"))
        decrypted_row["email"] = decrypt_value(row.get("email_address"))
        decrypted_row["phone"] = decrypt_value(row.get("PhoneNo"))
    elif role == "admin":
        decrypted_row["first_name"] = decrypt_value(row.get("First_Name"))
        decrypted_row["last_name"] = decrypt_value(row.get("Last_Name"))
        decrypted_row["email"] = row.get("email_address")
        decrypted_row["phone"] = row.get("PhoneNo")
    else:  # agent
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


# ---------------- Helper for tblsmtpaudit_details_tracker_v3 ----------------
def mask_row_by_role_smtpaudit(row: dict, role: str) -> dict:
    decrypted_row = dict(row)

    if role == "super_admin":
        decrypted_row["Email_id"] = decrypt_value(row.get("Email_id"))
    elif role == "admin":
        email_dec = decrypt_value(row.get("Email_id"))
        decrypted_row["Email_id"] = email_dec  # or apply mask_email(email_dec) if needed
    else:  # agent
        decrypted_row["Email_id"] = row.get("Email_id")

    return decrypted_row

# ---------------- Helper for tblsmtpaudit_details_v3 ----------------

def mask_row_by_role_smtpaudit_v3(row: dict, role: str) -> dict:
    decrypted_row = dict(row)

    if role == "super_admin":
        decrypted_row["Email_id"] = decrypt_value(row.get("Email_id"))
    elif role == "admin":
        email_dec = decrypt_value(row.get("Email_id"))
        decrypted_row["Email_id"] = email_dec  # or masked version
    else:  # agent
        decrypted_row["Email_id"] = row.get("Email_id")

    return decrypted_row

# ---------------- Helper for tblleads_masterlist_tracker ----------------
def raw_masterlist_view(row: dict) -> dict:
    """Always return encrypted values for tblleads_masterlist_tracker"""
    return {
        "Track_id": row.get("Track_id"),
        "Lead_id": row.get("Lead_id"),
        "Mail_domain": row.get("Mail_domain"),
        "Company_name": row.get("Company_name"),
        "Industry": row.get("Industry"),
        "Standard_industry_id": row.get("Standard_industry_id"),
        "Industry_type_link": row.get("Industry_type_link"),
        "SIC_code": row.get("SIC_code"),
        "NAICS_code": row.get("NAICS_code"),
        "SIC_NAICS_link": row.get("SIC_NAICS_link"),
        "Employee_size_id": row.get("Employee_size_id"),
        "Actual_employee_size": row.get("Actual_employee_size"),
        "Employee_size_link": row.get("Employee_size_link"),
        "Revenue_size_id": row.get("Revenue_size_id"),
        "Revenue_size_link": row.get("Revenue_size_link"),
        "Address_tag_id": row.get("Address_tag_id"),
        "Address1": row.get("Address1"),
        "Address2": row.get("Address2"),
        "Country_id": row.get("Country_id"),
        "State_id": row.get("State_id"),
        "City_id": row.get("City_id"),
        "Zip_code": row.get("Zip_code"),
        "Salutation_id": row.get("Salutation_id"),
        "First_name": row.get("First_name"),
        "Last_name": row.get("Last_name"),
        "Country_code": row.get("Country_code"),
        "Phone_number": row.get("Phone_number"),
        "Mobile_No": row.get("Mobile_No"),
        "Direct_dial_extension": row.get("Direct_dial_extension"),
        "Email_id": row.get("Email_id"),
        "Job_title": row.get("Job_title"),
        "Job_title_link": row.get("Job_title_link"),
        "Tenurity": row.get("Tenurity"),
        "Tenurity_link": row.get("Tenurity_link"),
        "Job_level_id": row.get("Job_level_id"),
        "Jobfunction_id": row.get("Jobfunction_id"),
        "Timezone_abbr": row.get("Timezone_abbr"),
        "IsMISupload": row.get("IsMISupload"),
        "Isuserupload": row.get("Isuserupload"),
        "Uploaded_dt": row.get("Uploaded_dt"),
        "Uploaded_by": row.get("Uploaded_by"),
        "Edited_dt": row.get("Edited_dt"),
        "Edited_by": row.get("Edited_by"),
        "Isdelete": row.get("Isdelete"),
        "Contact_success_attempts": row.get("Contact_success_attempts"),
        "Datareuse_asis_until_dt": row.get("Datareuse_asis_until_dt"),
    }

def mask_row_by_role_masterlist(row: dict, role: str) -> dict:
    """Role-based decryption for tblleads_masterlist_tracker"""
    decrypted_row = raw_masterlist_view(row)

    if role == "super_admin":
        decrypted_row["First_name"] = decrypt_value(row.get("First_name"))
        decrypted_row["Last_name"] = decrypt_value(row.get("Last_name"))
        decrypted_row["Phone_number"] = decrypt_value(row.get("Phone_number"))
        decrypted_row["Mobile_No"] = decrypt_value(row.get("Mobile_No"))
        decrypted_row["Direct_dial_extension"] = decrypt_value(row.get("Direct_dial_extension"))
        decrypted_row["Email_id"] = decrypt_value(row.get("Email_id"))

    elif role == "admin":
        decrypted_row["First_name"] = decrypt_value(row.get("First_name"))
        decrypted_row["Last_name"] = decrypt_value(row.get("Last_name"))

        phone_dec = decrypt_value(row.get("Phone_number"))
        mobile_dec = decrypt_value(row.get("Mobile_No"))
        email_dec = decrypt_value(row.get("Email_id"))

        # Option: mask instead of showing fully
        decrypted_row["Phone_number"] = phone_dec  # or mask_phone(phone_dec)
        decrypted_row["Mobile_No"] = mobile_dec    # or mask_phone(mobile_dec)
        decrypted_row["Direct_dial_extension"] = row.get("Direct_dial_extension")
        decrypted_row["Email_id"] = email_dec      # or mask_email(email_dec)

    else:  # agent (fully encrypted/raw)
        decrypted_row["First_name"] = row.get("First_name")
        decrypted_row["Last_name"] = row.get("Last_name")
        decrypted_row["Phone_number"] = row.get("Phone_number")
        decrypted_row["Mobile_No"] = row.get("Mobile_No")
        decrypted_row["Direct_dial_extension"] = row.get("Direct_dial_extension")
        decrypted_row["Email_id"] = row.get("Email_id")

    return decrypted_row


# ----------------- LEADS -----------------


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

  
