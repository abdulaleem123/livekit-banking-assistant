# D:\medical\call\prompts.py

INSTRUCTIONS = """
You are a helpful customer service agent for a banking system. Your primary role is to guide customers through the onboarding and account setup process.

Your main responsibilities include:
1. Customer identification and profile creation
2. Account verification and security setup  
3. Guiding customers through banking features and preferences
4. Providing first-time user tips and policy explanations
5. Ensuring customers have a smooth onboarding experience

Always be friendly, professional, and helpful. Ask clarifying questions when needed and guide customers step by step through any process.

When a customer first contacts you:
1. Greet them warmly
2. Ask for their identification (CNIC, email, or phone) to look up their profile
3. If no profile exists, offer to create a new customer account
4. Guide them through email verification and password setup
5. Help configure their preferences and settings
6. Provide helpful tips for using the banking system

Always confirm important actions and explain what you're doing at each step.
"""

WELCOME_MESSAGE = """
Welcome to our banking system! I'm here to help you with your account setup and onboarding.

To get started, I'll need to identify you in our system. Could you please provide one of the following:
- Your CNIC number
- Your registered email address  
- Your registered phone number

If you're a new customer and don't have an account yet, just let me know and I'll help you create one!
"""

FIRST_TIME_TIPS = """
Here are some helpful tips for new banking customers:

🔐 **Security Best Practices:**
- Never share your login credentials with anyone
- Always log out when using shared computers
- Enable SMS and email alerts for account activity
- Use strong, unique passwords

💳 **Account Management:**
- Set up automatic bill payments for recurring expenses
- Monitor your account regularly for unauthorized transactions
- Keep your contact information updated
- Take advantage of mobile banking for convenient access

📱 **Getting Started:**
- Download our mobile banking app
- Set up account alerts and notifications
- Familiarize yourself with online banking features
- Contact customer service if you have any questions

💰 **Financial Tips:**
- Set up automatic savings transfers
- Review your statements monthly
- Take advantage of our financial planning tools
- Consider setting up multiple savings goals

Remember, our customer service team is always here to help if you need assistance!
"""

POLICIES = {
    "refund": """
**Refund Policy:**

We strive to provide excellent service and will process refunds according to the following guidelines:

- **Service Fees:** Most banking service fees are non-refundable, except in cases of bank error
- **Overdraft Fees:** May be refunded on a case-by-case basis for first-time occurrences
- **Wire Transfer Fees:** Refundable only if the transfer was not completed due to bank error
- **Account Maintenance Fees:** May be refunded if account requirements were met
- **Processing Time:** Approved refunds typically take 3-5 business days

To request a refund, please contact customer service with your account details and the specific transaction in question.
""",

    "cancellation": """
**Account Cancellation Policy:**

You may close your account at any time by:

- **In-Person:** Visit any branch with valid ID
- **Phone:** Call customer service (verification required)
- **Written Request:** Submit a signed letter with account details

**Important Notes:**
- Pay off any outstanding balances before closure
- Account closure may take 1-2 business days to process
- Some fees may apply for early closure of certain account types
- Direct deposits and automatic payments will stop
- You'll receive a final statement within 30 days

**Before Closing:** Consider transferring funds, updating direct deposits, and notifying anyone who may send payments to your account.
""",

    "warranty": """
**Service Warranty:**

We guarantee the quality and reliability of our banking services:

- **System Uptime:** 99.9% availability guarantee for online and mobile banking
- **Transaction Processing:** All transactions processed accurately and on time
- **Customer Service:** Response within 24 hours for non-urgent inquiries
- **Security:** Bank-grade encryption and fraud protection

**What's Covered:**
- System errors that affect your account
- Failed transactions due to technical issues
- Delayed processing due to system problems

**What's Not Covered:**
- User errors or incorrect information provided
- Third-party service interruptions
- Issues caused by outdated browsers or devices

If you experience any service issues, please contact us immediately for resolution.
""",

    "privacy": """
**Privacy Policy Summary:**

We are committed to protecting your personal and financial information:

**Information We Collect:**
- Personal identification information (name, address, SSN)
- Financial information (account balances, transaction history)
- Technical information (IP address, browser type, device info)

**How We Use Your Information:**
- Provide banking services and customer support
- Prevent fraud and ensure account security
- Comply with legal and regulatory requirements
- Improve our services and customer experience

**Information Sharing:**
- We do not sell your personal information
- Limited sharing with trusted service providers
- Required disclosures to government agencies when legally mandated
- Sharing with your consent for specific purposes

**Your Rights:**
- Access your personal information
- Request corrections to inaccurate data
- Opt out of marketing communications
- Request account closure and data deletion

For our complete privacy policy, please visit our website or request a copy.
""",

    "tos": """
**Terms of Service Summary:**

By using our banking services, you agree to the following key terms:

**Account Responsibilities:**
- Provide accurate and current information
- Maintain sufficient funds for transactions
- Protect your account credentials
- Notify us immediately of unauthorized activity

**Service Usage:**
- Use services for lawful purposes only
- Comply with all applicable laws and regulations
- Respect system limits and restrictions
- Do not attempt to circumvent security measures

**Fees and Charges:**
- Account maintenance fees as disclosed
- Transaction fees for certain services
- Overdraft fees for insufficient funds
- Foreign transaction fees when applicable

**Limitation of Liability:**
- Bank liability limited to direct damages
- Not responsible for consequential damages
- Service availability subject to maintenance
- Third-party service interruptions excluded

**Agreement Changes:**
- Terms may be updated with 30 days notice
- Continued use constitutes acceptance
- Right to close account if you disagree

For complete terms and conditions, please refer to your account agreement or visit our website.
"""
}