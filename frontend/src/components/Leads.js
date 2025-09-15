import { useEffect, useState } from "react";
import axios from "axios";

function Leads() {
    const [data, setData] = useState({});
    const [selectedRole, setSelectedRole] = useState("super_admin");
    const [showDecrypted, setShowDecrypted] = useState(false);

    const fetchLeads = async (decrypted, role) => {
        const res = await axios.get("http://localhost:8000/leads", {
            params: {
                role,
                decrypted: decrypted ? 1 : 0
            }
        });
        setData(res.data);
    };

    const toggleEncryptDecrypt = () => {
        // toggle showDecrypted
        const newState = !showDecrypted;
        setShowDecrypted(newState);
        fetchLeads(newState, selectedRole);
    };

    useEffect(() => {
        // load encrypted view initially
        fetchLeads(false, selectedRole);
    }, [selectedRole]);

    return (
        <div className="container mt-4">
            <div className="d-flex justify-content-between align-items-center mb-4">
                <h3>📋 Select Role</h3>
                <select
                    className="select_role"
                    value={selectedRole}
                    onChange={e => {
                        setSelectedRole(e.target.value);
                        setShowDecrypted(false); // always go back to encrypted view when role changes
                    }}
                >
                    <option value="super_admin">Super Admin</option>
                    <option value="admin">Admin</option>
                    <option value="agent">Agent</option>
                </select>
            </div>
            <div className="d-flex justify-content-between align-items-center mb-4">
                <h3>📋 Leads Data</h3>
                <button
                    className="btn btn-primary btn-sm"
                    onClick={toggleEncryptDecrypt}
                    disabled={selectedRole === "agent"} // disable for agent
                >
                    {showDecrypted ? "🔒 Show Encrypted" : "🔑 Show Decrypted"}
                </button>
            </div>

            {/* ---------------- TABLE 1 ---------------- */}
            <div className="card mb-4 shadow-sm">
                <div className="card-header bg-dark text-white">
                    Table: tbltemp_dncleads_tracker
                </div>
                <div className="card-body p-0">
                    <div className="table-responsive">
                        {data.tbltemp_dncleads_tracker?.length > 0 ? (
                            <table className="table table-bordered table-hover">
                                <thead className="table-dark">
                                    <tr>
                                        <th>First</th><th>Last</th><th>Email</th><th>Phone</th>
                                        <th>Company</th><th>Domain</th><th>Campaign</th>
                                        <th>Date</th><th>Followed By</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    {data.tbltemp_dncleads_tracker.map((lead) => (
                                        <tr key={lead.id}>
                                            <td>{lead.first_name}</td>
                                            <td>{lead.last_name}</td>
                                            <td>{lead.email}</td>
                                            <td>{lead.phone}</td>
                                            <td>{lead.company}</td>
                                            <td>{lead.domain}</td>
                                            <td>{lead.campaign}</td>
                                            <td>{lead.date}</td>
                                            <td>{lead.followed_by}</td>
                                        </tr>
                                    ))}
                                </tbody>
                            </table>
                        ) : <p>No rows found.</p>}
                    </div>
                </div>
            </div>

            {/* ---------------- TABLE 2 ---------------- */}
            <div className="card mb-4 shadow-sm">
                <div className="card-header bg-dark text-white">
                    Table: tblsmtpaudit_details_tracker_v3
                </div>

                <div className="card-body p-0">
                    <div className="table-responsive">
                        {data.tblsmtpaudit_details_tracker_v3?.length > 0 ? (
                            <table className="table table-bordered table-hover">
                                <thead className="table-dark">
                                    <tr>
                                        <th>Track ID</th>
                                        <th>Record ID</th>
                                        <th>I Date</th>
                                        <th>Client ID</th>
                                        <th>Email ID</th>
                                        <th>Reason Code</th>

                                        <th>Tool1 ID</th><th>Tool1 Status</th><th>SMTP1 Result</th><th>SMTP1 Dt</th>
                                        <th>Tool2 ID</th><th>Tool2 Status</th><th>SMTP2 Result</th><th>SMTP2 Dt</th>
                                        <th>Tool3 ID</th><th>Tool3 Status</th><th>SMTP3 Result</th><th>SMTP3 Dt</th>
                                        <th>Tool4 ID</th><th>Tool4 Status</th><th>SMTP4 Result</th><th>SMTP4 Dt</th>
                                        <th>Tool5 ID</th><th>Tool5 Status</th><th>SMTP5 Result</th><th>SMTP5 Dt</th>
                                        <th>Tool6 ID</th><th>Tool6 Status</th><th>SMTP6 Result</th><th>SMTP6 Dt</th>
                                        <th>Tool7 ID</th><th>Tool7 Status</th><th>SMTP7 Result</th><th>SMTP7 Dt</th>
                                        <th>Tool8 ID</th><th>Tool8 Status</th><th>SMTP8 Result</th><th>SMTP8 Dt</th>

                                        <th>Final Status</th>
                                        <th>EBB Team</th>
                                        <th>Autoupload Dt</th>
                                        <th>Uploaded Dt</th>
                                        <th>Uploaded By</th>
                                        <th>Is Delete</th>
                                        <th>Is Verification Term Expired</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    {data.tblsmtpaudit_details_tracker_v3.map((row, i) => (
                                        <tr key={i}>
                                            <td>{row.Track_id}</td>
                                            <td>{row.Record_id}</td>
                                            <td>{row.iDate}</td>
                                            <td>{row.Client_id}</td>
                                            <td>{row.Email_id}</td>
                                            <td>{row.Reason_code}</td>

                                            <td>{row.Tool1_id}</td><td>{row.Tool1_status}</td><td>{row.SMTP1_result}</td><td>{row.SMTP1_dt}</td>
                                            <td>{row.Tool2_id}</td><td>{row.Tool2_status}</td><td>{row.SMTP2_result}</td><td>{row.SMTP2_dt}</td>
                                            <td>{row.Tool3_id}</td><td>{row.Tool3_status}</td><td>{row.SMTP3_result}</td><td>{row.SMTP3_dt}</td>
                                            <td>{row.Tool4_id}</td><td>{row.Tool4_status}</td><td>{row.SMTP4_result}</td><td>{row.SMTP4_dt}</td>
                                            <td>{row.Tool5_id}</td><td>{row.Tool5_status}</td><td>{row.SMTP5_result}</td><td>{row.SMTP5_dt}</td>
                                            <td>{row.Tool6_id}</td><td>{row.Tool6_status}</td><td>{row.SMTP6_result}</td><td>{row.SMTP6_dt}</td>
                                            <td>{row.Tool7_id}</td><td>{row.Tool7_status}</td><td>{row.SMTP7_result}</td><td>{row.SMTP7_dt}</td>
                                            <td>{row.Tool8_id}</td><td>{row.Tool8_status}</td><td>{row.SMTP8_result}</td><td>{row.SMTP8_dt}</td>

                                            <td>{row.Final_status}</td>
                                            <td>{row.EBB_team}</td>
                                            <td>{row.Autoupload_dt}</td>
                                            <td>{row.Uploaded_dt}</td>
                                            <td>{row.Uploaded_by}</td>
                                            <td>{row.Isdelete}</td>
                                            <td>{row.Isverificationtermexpired}</td>
                                        </tr>
                                    ))}
                                </tbody>
                            </table>
                        ) : <p>No rows found.</p>}
                    </div>
                </div>
            </div>

            {/* ---------------- TABLE 3 ---------------- */}
            <div className="card mb-4 shadow-sm">
                <div className="card-header bg-dark text-white">
                    Table: tblsmtpaudit_details_v3
                </div>
                <div className="card-body p-0">
                    <div className="table-responsive">
                        {data.tblsmtpaudit_details_v3?.length > 0 ? (
                            <table className="table table-bordered table-hover">
                                <thead className="table-dark">
                                    <tr>
                                        <th>Record ID</th>
                                        <th>I Date</th>
                                        <th>Client ID</th>
                                        <th>Email ID</th>
                                        <th>Reason Code</th>
                                        <th>Tool1 ID</th>
                                        <th>Tool1 Status</th>
                                        <th>SMTP1 Result</th>
                                        <th>SMTP1 Dt</th>
                                        <th>Tool2 ID</th>
                                        <th>Tool2 Status</th>
                                        <th>SMTP2 Result</th>
                                        <th>SMTP2 Dt</th>
                                        <th>Tool3 ID</th>
                                        <th>Tool3 Status</th>
                                        <th>SMTP3 Result</th>
                                        <th>SMTP3 Dt</th>
                                        <th>Tool4 ID</th>
                                        <th>Tool4 Status</th>
                                        <th>SMTP4 Result</th>
                                        <th>SMTP4 Dt</th>
                                        <th>Tool5 ID</th>
                                        <th>Tool5 Status</th>
                                        <th>SMTP5 Result</th>
                                        <th>SMTP5 Dt</th>
                                        <th>Tool6 ID</th>
                                        <th>Tool6 Status</th>
                                        <th>SMTP6 Result</th>
                                        <th>SMTP6 Dt</th>
                                        <th>Tool7 ID</th>
                                        <th>Tool7 Status</th>
                                        <th>SMTP7 Result</th>
                                        <th>SMTP7 Dt</th>
                                        <th>Tool8 ID</th>
                                        <th>Tool8 Status</th>
                                        <th>SMTP8 Result</th>
                                        <th>SMTP8 Dt</th>
                                        <th>Final Status</th>
                                        <th>EBB Team</th>
                                        <th>Autoupload Dt</th>
                                        <th>Uploaded Dt</th>
                                        <th>Uploaded By</th>
                                        <th>Is Delete</th>
                                        <th>Is Verification Term Expired</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    {data.tblsmtpaudit_details_v3.map((row, i) => (
                                        <tr key={i}>
                                            <td>{row.Record_id}</td>
                                            <td>{row.iDate}</td>
                                            <td>{row.Client_id}</td>
                                            <td>{row.Email_id}</td>
                                            <td>{row.Reason_code}</td>
                                            <td>{row.Tool1_id}</td>
                                            <td>{row.Tool1_status}</td>
                                            <td>{row.SMTP1_result}</td>
                                            <td>{row.SMTP1_dt}</td>
                                            <td>{row.Tool2_id}</td>
                                            <td>{row.Tool2_status}</td>
                                            <td>{row.SMTP2_result}</td>
                                            <td>{row.SMTP2_dt}</td>
                                            <td>{row.Tool3_id}</td>
                                            <td>{row.Tool3_status}</td>
                                            <td>{row.SMTP3_result}</td>
                                            <td>{row.SMTP3_dt}</td>
                                            <td>{row.Tool4_id}</td>
                                            <td>{row.Tool4_status}</td>
                                            <td>{row.SMTP4_result}</td>
                                            <td>{row.SMTP4_dt}</td>
                                            <td>{row.Tool5_id}</td>
                                            <td>{row.Tool5_status}</td>
                                            <td>{row.SMTP5_result}</td>
                                            <td>{row.SMTP5_dt}</td>
                                            <td>{row.Tool6_id}</td>
                                            <td>{row.Tool6_status}</td>
                                            <td>{row.SMTP6_result}</td>
                                            <td>{row.SMTP6_dt}</td>
                                            <td>{row.Tool7_id}</td>
                                            <td>{row.Tool7_status}</td>
                                            <td>{row.SMTP7_result}</td>
                                            <td>{row.SMTP7_dt}</td>
                                            <td>{row.Tool8_id}</td>
                                            <td>{row.Tool8_status}</td>
                                            <td>{row.SMTP8_result}</td>
                                            <td>{row.SMTP8_dt}</td>
                                            <td>{row.Final_status}</td>
                                            <td>{row.EBB_team}</td>
                                            <td>{row.Autoupload_dt}</td>
                                            <td>{row.Uploaded_dt}</td>
                                            <td>{row.Uploaded_by}</td>
                                            <td>{row.Isdelete}</td>
                                            <td>{row.Isverificationtermexpired}</td>
                                        </tr>
                                    ))}
                                </tbody>
                            </table>
                        ) : <p>No rows found.</p>}
                    </div>
                </div>

            </div>

            {/* ---------------- TABLE 4 ---------------- */}
            <div className="card mb-4 shadow-sm">
                <div className="card-header bg-dark text-white">
                    Table: tblleads_masterlist_tracker
                </div>
                <div className="card-body p-0">
                    <div className="table-responsive">
                        {data.tblleads_masterlist_tracker?.length > 0 ? (
                            <table className="table table-bordered table-hover">
                                <thead className="table-dark">
                                    <tr>
                                        <th>Track ID</th>
                                        <th>Lead ID</th>
                                        <th>Mail Domain</th>
                                        <th>Company Name</th>
                                        <th>Industry</th>
                                        <th>Standard Industry ID</th>
                                        <th>Industry Type Link</th>
                                        <th>SIC Code</th>
                                        <th>NAICS Code</th>
                                        <th>SIC/NAICS Link</th>
                                        <th>Employee Size ID</th>
                                        <th>Actual Employee Size</th>
                                        <th>Employee Size Link</th>
                                        <th>Revenue Size ID</th>
                                        <th>Revenue Size Link</th>
                                        <th>Address Tag ID</th>
                                        <th>Address1</th>
                                        <th>Address2</th>
                                        <th>Country ID</th>
                                        <th>State ID</th>
                                        <th>City ID</th>
                                        <th>Zip Code</th>
                                        <th>Salutation ID</th>
                                        <th>First Name</th>
                                        <th>Last Name</th>
                                        <th>Country Code</th>
                                        <th>Phone Number</th>
                                        <th>Mobile No</th>
                                        <th>Direct Dial Extension</th>
                                        <th>Email ID</th>
                                        <th>Job Title</th>
                                        <th>Job Title Link</th>
                                        <th>Tenurity</th>
                                        <th>Tenurity Link</th>
                                        <th>Job Level ID</th>
                                        <th>Job Function ID</th>
                                        <th>Timezone Abbr</th>
                                        <th>Is MIS Upload</th>
                                        <th>Is User Upload</th>
                                        <th>Uploaded Dt</th>
                                        <th>Uploaded By</th>
                                        <th>Edited Dt</th>
                                        <th>Edited By</th>
                                        <th>Is Delete</th>
                                        <th>Contact Success Attempts</th>
                                        <th>Data Reuse As-Is Until Dt</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    {data.tblleads_masterlist_tracker.map((row, i) => (
                                        <tr key={i}>
                                            <td>{row.Track_id}</td>
                                            <td>{row.Lead_id}</td>
                                            <td>{row.Mail_domain}</td>
                                            <td>{row.Company_name}</td>
                                            <td>{row.Industry}</td>
                                            <td>{row.Standard_industry_id}</td>
                                            <td>{row.Industry_type_link}</td>
                                            <td>{row.SIC_code}</td>
                                            <td>{row.NAICS_code}</td>
                                            <td>{row.SIC_NAICS_link}</td>
                                            <td>{row.Employee_size_id}</td>
                                            <td>{row.Actual_employee_size}</td>
                                            <td>{row.Employee_size_link}</td>
                                            <td>{row.Revenue_size_id}</td>
                                            <td>{row.Revenue_size_link}</td>
                                            <td>{row.Address_tag_id}</td>
                                            <td>{row.Address1}</td>
                                            <td>{row.Address2}</td>
                                            <td>{row.Country_id}</td>
                                            <td>{row.State_id}</td>
                                            <td>{row.City_id}</td>
                                            <td>{row.Zip_code}</td>
                                            <td>{row.Salutation_id}</td>
                                            <td>{row.First_name}</td>
                                            <td>{row.Last_name}</td>
                                            <td>{row.Country_code}</td>
                                            <td>{row.Phone_number}</td>
                                            <td>{row.Mobile_No}</td>
                                            <td>{row.Direct_dial_extension}</td>
                                            <td>{row.Email_id}</td>
                                            <td>{row.Job_title}</td>
                                            <td>{row.Job_title_link}</td>
                                            <td>{row.Tenurity}</td>
                                            <td>{row.Tenurity_link}</td>
                                            <td>{row.Job_level_id}</td>
                                            <td>{row.Jobfunction_id}</td>
                                            <td>{row.Timezone_abbr}</td>
                                            <td>{row.IsMISupload}</td>
                                            <td>{row.Isuserupload}</td>
                                            <td>{row.Uploaded_dt}</td>
                                            <td>{row.Uploaded_by}</td>
                                            <td>{row.Edited_dt}</td>
                                            <td>{row.Edited_by}</td>
                                            <td>{row.Isdelete}</td>
                                            <td>{row.Contact_success_attempts}</td>
                                            <td>{row.Datareuse_asis_until_dt}</td>
                                        </tr>
                                    ))}
                                </tbody>
                            </table>
                        ) : <p>No rows found.</p>}
                    </div>
                </div>


            </div>
        </div>
    );
}

export default Leads;
