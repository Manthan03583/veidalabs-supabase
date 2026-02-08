from database import supabase

def seed_data():
    # Insert a sample PPT and Video as requested [cite: 86, 87]
    sample_data = [
        {
            "title": "Introduction to RAG", 
            "type": "ppt", 
            "url": "https://your-project.supabase.co/storage/v1/object/public/resources/intro_rag.pptx"
        },
        {
            "title": "RAG Tutorial Video", 
            "type": "video", 
            "url": "https://your-project.supabase.co/storage/v1/object/public/resources/rag_video.mp4"
        }
    ]
    
    try:
        response = supabase.table("resources").insert(sample_data).execute()
        print("Success: Sample data seeded!")
    except Exception as e:
        print(f"Error seeding data: {e}")

if __name__ == "__main__":
    seed_data()