-- Image sections: an image stored in R2, indexed by a vision-model description of it.
ALTER TABLE sections ADD COLUMN kind TEXT NOT NULL DEFAULT 'text';   -- text | image
ALTER TABLE sections ADD COLUMN image_key TEXT;                       -- R2 key of the image
ALTER TABLE sections ADD COLUMN image_mime TEXT;
ALTER TABLE sections ADD COLUMN caption_model TEXT;
CREATE INDEX idx_sections_kind ON sections(file_path, kind);
