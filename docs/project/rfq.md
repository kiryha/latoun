# Preliminary supplier RFQ

The Alibaba inquiry introduces Latoun's US-market wall-device concept to potential OEM/ODM partners. The emphasis is existing US-listed or certified electrical cores, substantial real-metal visible components, LED-compatible rotary dimming, and the supplier's proposed route to certification of the complete assembly. A core's listing does not automatically cover the finished product. The RFQ is preliminary and does not set production dimensions or commit an order.

The visual reference shows a toggle switch. The broader product model also considers push-button switches; the final mechanism is open. The PDF includes all 14 scene-derived revision 005 drawing sheets as design references, not released manufacturing drawings. Mechanisms, materials, interfaces and tolerances remain unresolved. SOLIDWORKS 2026 or STEP files can be shared with selected suppliers under a confidentiality agreement.

## Current context

The RFQ has been submitted on Alibaba and manufacturer discussions are underway.
The current direction is to adapt existing supplier solutions; the preliminary
RFQ and its design references record the inquiry context, rather than a final
custom-device specification. Record supplier evidence in `project/` and resulting
decisions in `docs/project/` as they become available.

Large references and generated PDFs live in the companion
`OneDrive/projects/latoun` folder. The paths below are workstation examples;
pass the corresponding paths explicitly on other machines.

## Rebuild

The editable Alibaba text is `project/tools/rfq/detailed_requirements.txt`. The PDF content is in `project/tools/rfq/create_rfq.py`. Install Python packages `reportlab`, `Pillow`, and `pypdf`, then from the repository root run:

```powershell
python project/tools/rfq/create_rfq.py --image "C:\Users\kko8\OneDrive\projects\latoun\RFQ\renders\latoun_devices.jpg" --drawings "C:\Users\kko8\OneDrive\projects\latoun\prod\3D\render\model_to_blueprint\005\drawings.pdf" --output-dir "C:\Users\kko8\OneDrive\projects\latoun\RFQ"
```

This writes `Latoun_Preliminary_RFQ.pdf` and `Alibaba_Detailed_Requirements.txt`. The output directory and render are local project files, outside the repository; do not commit them unintentionally. Review the PDF and Alibaba form before posting. The sample, pilot and production quantities are quote scenarios, not an order; the Alibaba form's sourcing quantity should be chosen by the buyer.
