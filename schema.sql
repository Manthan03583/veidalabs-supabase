CREATE TABLE profiles (
  id UUID REFERENCES auth.users ON DELETE CASCADE PRIMARY KEY,
  full_name TEXT,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);


CREATE TABLE resources (
  id SERIAL PRIMARY KEY,
  title TEXT NOT NULL,
  type TEXT CHECK (type IN ('ppt', 'video')),
  url TEXT NOT NULL,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);


CREATE TABLE queries (
  id SERIAL PRIMARY KEY,
  user_id UUID REFERENCES auth.users,
  query_text TEXT NOT NULL,
  response_text TEXT,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);


ALTER TABLE queries ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can view own query history" ON queries
  FOR SELECT USING (auth.uid() = user_id);