# ==========================================
# CYBER OSINT BOT - CONFIGURATION FILE
# ==========================================
# Edit kar sakte ho easily - Sab URLs yaha hain
# ==========================================

# Bot Token
BOT_TOKEN = "8743114427:AAGPQfeGMV5_G1_ru5Z5YidNs7nL3uhbuxA"

# Admin User ID
ADMIN_ID = 7257107676

# Support Contact
SUPPORT_USERNAME = "@F4Urms"

# ==========================================
# API ENDPOINTS - Yaha apne URLs daal dena
# ==========================================

API_ENDPOINTS = {

    # 🚗 RC Info
    "rc": "https://cyber-owner-api.vercel.app/rc?key=OWNER_TEST&rc={query}",

    # 🪪 Aadhaar Info
    "aadhar": "https://cyber-owner-api.vercel.app/aadhar?key=OWNER_TEST&aadharNumber={query}",

    # 💳 UPI Info
    "upi": "https://cyber-owner-api.vercel.app/upi?key=OWNER_TEST&term={query}",

    # 🐙 GitHub Info
    "github": "https://cyber-owner-api.vercel.app/github?key=OWNER_TEST&term={query}",

    # 📮 Pincode Info
    "pincode": "https://cyber-owner-api.vercel.app/pincode?key=OWNER_TEST&value={query}",

    # 🏦 IFSC Info
    "ifsc": "https://cyber-owner-api.vercel.app/ifsc?key=OWNER_TEST&value={query}",

    # 📱 Number Info
    "num": "https://cyber-owner-api.vercel.app/num2info?key=OWNER_TEST&number={query}",

    # 🪪 PAN Info
    "pan": "https://cyber-owner-api.vercel.app/pan?key=OWNER_TEST&value={query}",

    # 📧 Email Info
    "email": "https://cyber-owner-api.vercel.app/email?key=OWNER_TEST&value={query}",

    # 🌐 IP Info
    "ip": "https://cyber-owner-api.vercel.app/ip?key=OWNER_TEST&term={query}",

    # 🧾 GST Info
    "gst": "https://cyber-owner-api.vercel.app/gst?key=OWNER_TEST&value={query}"
}

# ==========================================
# RATE LIMITING SETTINGS
# ==========================================
RATE_LIMIT_SECONDS = 5  # Har search ke beech minimum gap
MAX_SEARCHES_PER_DAY = 150 # Per user daily limit (optional)

# ==========================================
# DATABASE SETTINGS
# ==========================================
DATABASE_NAME = "zexx_bot.db"

# ==========================================
# MESSAGES - Customize kar sakte ho
# ==========================================

WELCOME_MESSAGE = f"""🚀 Welcome to CYBER-OSINT 🚀{chr(10)}{chr(10)}
📊 Daily Free Usage:{chr(10)}
• FREE searches every day{chr(10)}
• Works only in groups to protect your privacy{chr(10)}{chr(10)}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{chr(10)}
🔧 Available Commands:{chr(10)}{chr(10)}

/num — Find details linked to a mobile number{chr(10)}
/aadhar — Lookup details of a 12-digit Aadhaar number{chr(10)}
/pan — PAN card information lookup{chr(10)}
/upi — UPI ID information lookup{chr(10)}
/email — Email address information lookup{chr(10)}
/ip — IP address information lookup{chr(10)}
/github — GitHub user profile lookup{chr(10)}
/pincode — Indian post office & PIN details{chr(10)}
/ifsc — Bank IFSC code information{chr(10)}
/gst — GST number details lookup{chr(10)}
/rc — Vehicle RC information lookup{chr(10)}{chr(10)}

🛡️ Protection Services:{chr(10)}
/protectnum — Protect your mobile number from searches{chr(10)}
/protectaadhar — Protect your Aadhaar from searches{chr(10)}{chr(10)}

💰 Support & Credits:{chr(10)}
/donate — Support our services with donations{chr(10)}
/support — Contact support team for help{chr(10)}{chr(10)}

🔧 Business Services:{chr(10)}
/makebot — Order your own custom OSINT bot{chr(10)}
/buyapi — Buy private API access{chr(10)}
/buydb — Purchase premium databases{chr(10)}{chr(10)}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{chr(10)}
⚡ Powered by: @F4Urms{chr(10)}
🛡️ Stay Safe | Respect Privacy | Use Responsibly """

FORCE_JOIN_MESSAGE = f"⚠️ Access Denied!{chr(10)}{chr(10)}Please join our channel first to use this bot:{chr(10)}👉 {{channel_link}}{chr(10)}{chr(10)}After joining, try again! ✅"

NOT_IN_GROUP_MESSAGE = f"❌ This bot only works in groups!{chr(10)}{chr(10)}Add me to your group to use OSINT features.{chr(10)}Contact: {SUPPORT_USERNAME}"

RATE_LIMIT_MESSAGE = f"⏳ Slow down!{chr(10)}{chr(10)}Please wait {{seconds}} seconds before next search.{chr(10)}{chr(10)}This prevents spam and keeps service fast for everyone! 🚀"

BLACKLISTED_MESSAGE = f"🚫 Access Denied{chr(10)}{chr(10)}You have been blacklisted from using this bot.{chr(10)}Contact: {SUPPORT_USERNAME}"

PROCESSING_MESSAGE = "⏳ Processing your request...Please wait..."

ERROR_MESSAGE = f"❌ Something went wrong!{chr(10)}{chr(10)}Please try again or contact: {SUPPORT_USERNAME}"

MAINTENANCE_MODE_MESSAGE = f"🔧 Maintenance Mode{chr(10)}{chr(10)}Bot is currently under maintenance.{chr(10)}Please try again later!{chr(10)}{chr(10)}Contact: {SUPPORT_USERNAME}"

MISSING_QUERY_MESSAGE = f"❌ Missing Query!{chr(10)}{chr(10)}Please provide the required information.{chr(10)}{chr(10)}📝 Example: /{{command}} {{example}}"

# DM Messages for business commands
DM_CONTACT_MESSAGE = f"📩 For this service, please contact:{chr(10)}👉 {SUPPORT_USERNAME}{chr(10)}{chr(10)}We'll assist you shortly! ✨"

# Admin Panel Messages
ADMIN_PANEL_MESSAGE = f"🔐 Admin Control Panel{chr(10)}{chr(10)}Welcome, Boss! Choose an option below:"

ADMIN_PANEL_BUTTONS = [
    ["📊 Statistics", "👥 User List"],
    ["📢 Broadcast", "🔔 Notification"],
    ["🚫 Blacklist User", "✅ Unblacklist User"],
    ["📺 Force Channels", "📋 Search Logs"],
    ["🔧 Maintenance Mode", "🔄 Refresh Panel"]
]

# Command Examples for error messages
COMMAND_EXAMPLES = {

    "rc": "MH14KK9159",
    "aadhar": "393933081942",
    "upi": "example@upi",
    "github": "bitaimkingfree",
    "pincode": "110001",
    "ifsc": "SBIN0000001",
    "num": "9781209151",
    "pan": "ABCDE1234F",
    "email": "example@gmail.com",
    "ip": "8.8.8.8",
    "gst": "27AABCI6363G3ZH"

}
