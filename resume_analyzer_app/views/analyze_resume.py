import fitz
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render
from ..services import analyze_with_groq


@csrf_exempt
def analyze_resume(request):
    context = {}
    if request.method == "POST":
        try:
            resume_file = request.FILES.get("resume")
            if not resume_file:
                return render(
                    request,
                    "website/analyze_resume.html",
                    {"error": "No file uploaded. Please upload a PDF resume."},
                )
            if not resume_file.name.endswith(".pdf"):
                return render(
                    request,
                    "website/analyze_resume.html",
                    {"error": "Invalid file type. Please upload a PDF resume."},
                )

            pdf_document = fitz.open(stream=resume_file.read(), filetype="pdf")

            extracted_text = ""
            for page in pdf_document:
                extracted_text += page.get_text()

            pdf_document.close()
            if not extracted_text.strip():
                return render(
                    request,
                    "website/analyze_resume.html",
                    {
                        "error": "No text found in the PDF. Please ensure the PDF contains text."
                    },
                )

            analysis_result = analyze_with_groq(extracted_text)

            if "error" in analysis_result:
                return render(
                    request,
                    "website/analyze_resume.html",
                    {"error": analysis_result["error"]},
                )

            return render(
                request,
                "website/analyze_resume.html",
                {
                    "analysis_result": analysis_result,
                },
            )
        except Exception as e:
            return render(
                request,
                "website/analyze_resume.html",
                {"error": f"An error occurred while processing the resume: {str(e)}"},
            )
    return render(request, "website/analyze_resume.html", context)
