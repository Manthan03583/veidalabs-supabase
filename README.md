Learn with Jiji - AI Learning Companion (Backend)

This repository contains the server-side implementation for Learn with Jiji, a product-led AI application designed to help professionals and teams learn about AI. The backend powers the search-and-respond flow, providing users with structured answers and relevant learning resources.

🚀 Getting Started

Prerequisites
* Python 3.9+
* A Supabase Project (Database, Auth, and Storage)

Installation

1. Clone the repository:
   ```bash
   git clone <your-repo-link>
   cd learn-with-jiji
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Environment Configuration:
   Create a `.env` file in the root directory and add your Supabase credentials.
   **Note**: Ensure this file is ignored by git to follow security best practices.
   ```
   SUPABASE_URL=your_supabase_project_url
   SUPABASE_KEY=your_supabase_anon_key
   ```

Running the Server

Start the FastAPI server using Uvicorn:
```bash
uvicorn main:app --reload
```
The API will be available at `http://127.0.0.1:8000`.

📡 API Endpoints

POST /ask-jiji

Accepts a user query and returns a structured response including a generated answer and relevant learning resources (PPTs and Videos).

Request Body:
```json
{
  "query": "Explain RAG"
}
```

Response Body:
```json
{
  "answer": "Retrieval-Augmented Generation (RAG) combines search with large language models...",
  "resources": [
    {
      "title": "Introduction to RAG",
      "type": "ppt",
      "url": "[https://supabase-storage-link.pptx](https://supabase-storage-link.pptx)"
    },
    {
      "title": "RAG Tutorial Video",
      "type": "video",
      "url": "[https://supabase-storage-link.mp4](https://supabase-storage-link.mp4)"
    }
  ]
}
```

🛡️ Security & Supabase Implementation

Row Level Security (RLS)
* **Implementation**: RLS is enabled on the `queries` table to ensure strict data privacy between users.
* **Policy**: A select/insert policy is implemented so that authenticated users can only interact with their own query history (`auth.uid() = user_id`).
* **Validation**: All inputs are validated using Pydantic schemas to prevent injection and ensure the API consumes clean data contracts.

Database Schema

The backend utilizes three primary tables:
* `profiles`: Manages user-specific metadata.
* `resources`: Stores searchable titles and signed URLs for PPT and Video assets hosted in Supabase Storage.
* `queries`: Tracks the learning history for each user.


