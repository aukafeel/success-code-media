EXPLAINERS = [{
 "id": "k0103", "when": "2027-01-03T08:30:00", "tag": "AI EXPLAINED",
 "title": "How AI reads\nyour documents",
 "scenes": [
  {"type": "title", "sub": "OCR and document AI, explained",
   "say": "How does A.I. read a pile of invoices, contracts and forms? It's called document A.I., and it goes far beyond simple scanning."},
  {"type": "hub", "heading": "Paperwork in, data out", "center": "Document AI",
   "nodes": [["Invoices", ""], ["Receipts", ""], ["Contracts", ""], ["Forms", ""], ["Emails", ""]],
   "say": "Document A.I. turns paperwork into data. It reads invoices, receipts, contracts, application forms and even emails, and pulls out the details your systems need."},
  {"type": "stats", "heading": "Three kinds of documents",
   "items": [["Fixed", "structured forms"], ["Varied", "invoices, statements"], ["Free", "contracts, emails"]],
   "say": "Documents come in three kinds. Structured forms have fixed layouts. Semi-structured ones, like invoices, move fields around. Unstructured ones, like contracts, are free-flowing text."},
  {"type": "flow", "heading": "How it works",
   "nodes": [["Capture", "scan or file"], ["OCR", "image to text"], ["Classify", "what document?"], ["Extract", "key fields"], ["Validate", "check the rules"], ["Export", "to your systems"]],
   "say": "First, a scan or file is captured. O.C.R., optical character recognition, turns the image into text. Then A.I. works out the document type, extracts the key fields, validates them, and sends them to your systems."},
  {"type": "funnel", "heading": "Validation: the safety net",
   "items": ["All extracted fields", "Checked against rules", "Low confidence flagged", "Human review", "Approved data"],
   "say": "Validation is the safety net. Every field is checked against business rules, and anything with low confidence is flagged for a person to review before the data is approved."},
  {"type": "timeline", "heading": "One invoice, start to finish",
   "items": [["9:00", "Invoice arrives"], ["9:01", "Fields extracted"], ["9:02", "Matched to order"], ["9:10", "Mismatch reviewed"], ["9:15", "Ready to pay"]],
   "note": "illustrative example",
   "say": "Picture an invoice arriving at nine. A minute later its fields are extracted and matched to the purchase order. If the total doesn't match, a person checks it, and then it's ready to pay."},
  {"type": "takeaway", "text": "OCR reads the letters. Document AI understands the page.", "highlight": "understands the page",
   "say": "Remember this. O.C.R. reads the letters. Document A.I. understands the page."},
 ],
 "body": """How does AI read a pile of invoices, contracts and forms?

The answer is document AI, also called intelligent document processing. It goes well beyond scanning.

OCR, optical character recognition, turns an image of text into characters a computer can read. But OCR alone does not know what a document is or what the words mean. Document AI adds that understanding.

How it works:
1. Capture: a scan, photo, PDF or email attachment comes in
2. OCR: the image is turned into text
3. Classify: AI works out the document type, such as an invoice or a contract
4. Extract: it finds the key fields, like supplier, date and amount due
5. Validate: fields are checked against business rules, and low-confidence ones are flagged for a person
6. Export: clean data goes into your finance, CRM or case system

It handles three kinds of documents:
- Structured: fixed forms
- Semi-structured: invoices, purchase orders and bank statements, where fields move around
- Unstructured: contracts, notes and emails

Common uses include accounts payable, insurance claims, loan applications, patient intake forms, HR onboarding and customs paperwork.

The key to doing it well is the human check. Let AI handle the routine pages, and route anything unusual to a person, whose corrections help the system improve over time.

The simple version: OCR reads the letters. Document AI understands the page.""",
 "tags": "#AIExplained #DocumentAI #OCR #IntelligentAutomation #Productivity",
}]
