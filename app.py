# # app.py - Flask API entrypoint
# import os
# import sys
# from utils.extract import extract_text_from_file
# from flask import Flask, request, jsonify
# from flask_sqlalchemy import SQLAlchemy
# from flask_cors import CORS
# from utils.extract import extract_text_from_file
# from utils.skills import load_canonical_skills, extract_skills_from_text
# from utils.embeddings import EmbeddingService
# from utils.scoring import compute_combined_score, top_matching_sentences
# sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# # Flask app
# app = Flask(__name__)
# CORS(app)

# # DB config — change to your DB values or use env vars
# DB_USER = os.getenv("DB_USER", "root")
# DB_PASS = os.getenv("DB_PASS", "root")
# DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
# DB_NAME = os.getenv("DB_NAME", "ats")
# app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:root@127.0.0.1/ats"
# app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# db = SQLAlchemy(app)

# # Simple models (persist resumes)
# class Resume(db.Model):
#     __tablename__ = "resumes"
#     id = db.Column(db.Integer, primary_key=True)
#     filename = db.Column(db.String(255))
#     text = db.Column(db.Text)
#     created_at = db.Column(db.DateTime, server_default=db.func.now())

# db.create_all()

# # Load resources
# SKILLS_FILE = os.path.join(os.path.dirname(__file__), "data", "skills.txt")
# CANONICAL_SKILLS = load_canonical_skills(SKILLS_FILE)
# embedder = EmbeddingService(model_name="all-MiniLM-L6-v2")  # lightweight & fast

# @app.route("/api/score", methods=["POST"])
# def score_resume():
#     """
#     Expects multipart form:
#       resume: file
#       job_description: text
#       required_skills: optional comma-separated text
#     """
#     job_desc = request.form.get("job_description", "") or ""
#     job_skills = request.form.get("required_skills", "")
#     required_skills = [s.strip().lower() for s in job_skills.split(",") if s.strip()] if job_skills else []

#     f = request.files.get("resume")
#     if not f:
#         return jsonify({"error": "resume file missing"}), 400

#     tmp_path = os.path.join("/tmp", f.filename)
#     f.save(tmp_path)

#     # 1. extract text
#     resume_text = extract_text_from_file(tmp_path)

#     # 2. extract skills
#     found_skills = extract_skills_from_text(resume_text, CANONICAL_SKILLS)

#     # 3. semantic similarity (-1..1)
#     sem = embedder.semantic_similarity(job_desc, resume_text)

#     # 4. skill coverage (0..1)
#     matched = set(required_skills).intersection(found_skills)
#     skill_cov = (len(matched) / len(required_skills)) if required_skills else 0.0

#     # 5. experience fit (placeholder — parse dates for production)
#     experience_fit = 1.0

#     # 6. combined score (0..100)
#     final = compute_combined_score(sem, skill_cov, experience_fit)

#     # 7. top matching sentences for explanation
#     top_pairs = top_matching_sentences(job_desc, resume_text, embedder.model, top_k=5)

#     # persist resume
#     r = Resume(filename=f.filename, text=resume_text)
#     db.session.add(r)
#     db.session.commit()

#     result = {
#         "final_score": final,
#         "semantic": sem,
#         "skill_coverage": skill_cov,
#         "found_skills": sorted(list(found_skills)),
#         "matched_skills": sorted(list(matched)),
#         "missing_skills": [s for s in required_skills if s not in matched],
#         "top_matches": top_pairs
#     }
#     return jsonify(result), 200

# if __name__ == "__main__":
#     app.run(debug=True, port=5000)
 
# app.py - Flask API entrypoint
# 

# import os
# import sys

# from flask import Flask, request, jsonify
# from flask_sqlalchemy import SQLAlchemy
# from flask_cors import CORS

# # Import utility functions from flattened files
# from extract import extract_text_from_file
# from skills import load_canonical_skills, extract_skills_from_text
# from embeddings import EmbeddingService
# from scoring import compute_combined_score, top_matching_sentences

# # Flask app
# app = Flask(__name__)
# CORS(app)

# # DB config
# DB_USER = os.getenv("DB_USER", "root")
# DB_PASS = os.getenv("DB_PASS", "root")
# DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
# DB_NAME = os.getenv("DB_NAME", "ats")
# app.config["SQLALCHEMY_DATABASE_URI"] = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}"
# app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# db = SQLAlchemy(app)

# # Resume table
# class Resume(db.Model):
#     __tablename__ = "resumes"
#     id = db.Column(db.Integer, primary_key=True)
#     filename = db.Column(db.String(255))
#     text = db.Column(db.Text)
#     created_at = db.Column(db.DateTime, server_default=db.func.now())

# # Create tables inside app context to avoid "Working outside of application context" error
# with app.app_context():
#     db.create_all()

# # Load resources
# SKILLS_FILE = os.path.join(os.path.dirname(__file__), "data", "skills.txt")
# CANONICAL_SKILLS = load_canonical_skills(SKILLS_FILE)
# embedder = EmbeddingService(model_name="all-MiniLM-L6-v2")

# @app.route("/api/score", methods=["POST"])
# def score_resume():
#     job_desc = request.form.get("job_description", "") or ""
#     job_skills = request.form.get("required_skills", "")
#     required_skills = [s.strip().lower() for s in job_skills.split(",") if s.strip()] if job_skills else []

#     f = request.files.get("resume")
#     if not f:
#         return jsonify({"error": "resume file missing"}), 400

#     tmp_path = os.path.join(os.getenv("TEMP", "/tmp"), f.filename)
#     f.save(tmp_path)

#     # Extract text from resume
#     resume_text = extract_text_from_file(tmp_path)

#     # Extract skills from resume
#     found_skills = extract_skills_from_text(resume_text, CANONICAL_SKILLS)

#     # Semantic similarity between job description and resume
#     sem = embedder.semantic_similarity(job_desc, resume_text)

#     # Skill matching
#     matched = set(required_skills).intersection(found_skills)
#     skill_cov = (len(matched) / len(required_skills)) if required_skills else 0.0

#     # Placeholder experience fit
#     experience_fit = 1.0

#     # Compute final score
#     final = compute_combined_score(sem, skill_cov, experience_fit)

#     # Top matching sentences for explanation
#     top_pairs = top_matching_sentences(job_desc, resume_text, embedder.model, top_k=5)

#     # Persist resume in DB
#     r = Resume(filename=f.filename, text=resume_text)
#     db.session.add(r)
#     db.session.commit()

#     result = {
#         "final_score": final,
#         "semantic": sem,
#         "skill_coverage": skill_cov,
#         "found_skills": sorted(list(found_skills)),
#         "matched_skills": sorted(list(matched)),
#         "missing_skills": [s for s in required_skills if s not in matched],
#         "top_matches": top_pairs
#     }
#     return jsonify(result), 200

# if __name__ == "__main__":
#     app.run(debug=True, port=5000)

# import os
# from flask import Flask, request, jsonify
# from flask_sqlalchemy import SQLAlchemy
# from flask_cors import CORS
# from flask_restx import Api, Resource, fields

# # Import your utils
# from extract import extract_text_from_file
# from skills import load_canonical_skills, extract_skills_from_text
# from embeddings import EmbeddingService
# from scoring import compute_combined_score, top_matching_sentences

# app = Flask(__name__)
# CORS(app)

# # Swagger API
# api = Api(app, version="1.0", title="ATS Resume Checker API",
#           description="Upload a resume and get a score against a job description")

# # DB config
# DB_USER = os.getenv("DB_USER", "root")
# DB_PASS = os.getenv("DB_PASS", "root")
# DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
# DB_NAME = os.getenv("DB_NAME", "ats")
# app.config["SQLALCHEMY_DATABASE_URI"] = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}"
# app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
# db = SQLAlchemy(app)

# # Resume table
# class Resume(db.Model):
#     __tablename__ = "resumes"
#     id = db.Column(db.Integer, primary_key=True)
#     filename = db.Column(db.String(255))
#     text = db.Column(db.Text)
#     created_at = db.Column(db.DateTime, server_default=db.func.now())

# with app.app_context():
#     db.create_all()

# # Load resources
# SKILLS_FILE = os.path.join(os.path.dirname(__file__), "data", "skills.txt")
# CANONICAL_SKILLS = load_canonical_skills(SKILLS_FILE)
# embedder = EmbeddingService(model_name="all-MiniLM-L6-v2")

# # Swagger model for POST
# resume_model = api.model('ResumeScore', {
#     'job_description': fields.String(required=True, description="Job description text"),
#     'required_skills': fields.String(required=False, description="Comma separated skills"),
# })

# upload_parser = api.parser()
# upload_parser.add_argument('resume', location='files', type='file', required=True, help='Resume file')

# @api.route('/api/score')
# class ScoreResume(Resource):
#     @api.expect(upload_parser, resume_model)
#     def post(self):
#         """Score a resume against a job description"""
#         args = upload_parser.parse_args()
#         f = args.get('resume')
#         job_desc = request.form.get("job_description", "")
#         job_skills = request.form.get("required_skills", "")
#         required_skills = [s.strip().lower() for s in job_skills.split(",") if s.strip()] if job_skills else []

#         if not f:
#             return {"error": "Resume file missing"}, 400

#         tmp_path = os.path.join(os.getenv("TEMP", "/tmp"), f.filename)
#         f.save(tmp_path)

#         # Extract text & skills
#         resume_text = extract_text_from_file(tmp_path)
#         found_skills = extract_skills_from_text(resume_text, CANONICAL_SKILLS)
#         sem = embedder.semantic_similarity(job_desc, resume_text)
#         matched = set(required_skills).intersection(found_skills)
#         skill_cov = (len(matched) / len(required_skills)) if required_skills else 0.0
#         experience_fit = 1.0
#         final = compute_combined_score(sem, skill_cov, experience_fit)
#         top_pairs = top_matching_sentences(job_desc, resume_text, embedder.model, top_k=5)

#         # Persist resume
#         r = Resume(filename=f.filename, text=resume_text)
#         db.session.add(r)
#         db.session.commit()

#         return {
#             "final_score": final,
#             "semantic": sem,
#             "skill_coverage": skill_cov,
#             "found_skills": sorted(list(found_skills)),
#             "matched_skills": sorted(list(matched)),
#             "missing_skills": [s for s in required_skills if s not in matched],
#             "top_matches": top_pairs
#         }, 200

#     def get(self):
#         """Test endpoint to see if API is running"""
#         return {"message": "API is alive! Use POST to /api/score to score resumes."}, 200

# if __name__ == "__main__":
#     app.run(debug=True, port=5000)

# import os
# from flask import Flask, request, jsonify
# from flask_sqlalchemy import SQLAlchemy
# from flask_cors import CORS
# from flask_restx import Api, Resource, fields, reqparse

# # Utils
# from extract import extract_text_from_file
# from skills import load_canonical_skills, extract_skills_from_text
# from embeddings import EmbeddingService
# from scoring import compute_combined_score, top_matching_sentences

# app = Flask(__name__)
# CORS(app)

# # Swagger API
# api = Api(app, version="1.0", title="ATS Resume Checker API",
#           description="Upload a resume and get a score against a job description")

# # DB config
# DB_USER = os.getenv("DB_USER", "root")
# DB_PASS = os.getenv("DB_PASS", "root")
# DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
# DB_NAME = os.getenv("DB_NAME", "ats")
# app.config["SQLALCHEMY_DATABASE_URI"] = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}"
# app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
# db = SQLAlchemy(app)

# # Resume table
# class Resume(db.Model):
#     __tablename__ = "resumes"
#     id = db.Column(db.Integer, primary_key=True)
#     filename = db.Column(db.String(255))
#     text = db.Column(db.Text)
#     created_at = db.Column(db.DateTime, server_default=db.func.now())

# with app.app_context():
#     db.create_all()

# # Load resources
# SKILLS_FILE = os.path.join(os.path.dirname(__file__), "data", "skills.txt")
# CANONICAL_SKILLS = load_canonical_skills(SKILLS_FILE)
# embedder = EmbeddingService(model_name="all-MiniLM-L6-v2")

# # Swagger parser for file uploads
# upload_parser = reqparse.RequestParser()
# upload_parser.add_argument('resume', location='files', type='FileStorage', required=True, help='Resume file is required')
# upload_parser.add_argument('job_description', location='form', type=str, required=True, help='Job description is required')
# upload_parser.add_argument('required_skills', location='form', type=str, required=False, help='Comma separated skills')

# @api.route('/api/score')
# class ScoreResume(Resource):
#     @api.expect(upload_parser)
#     def post(self):
#         """Score a resume against a job description"""
#         args = upload_parser.parse_args()
#         f = args.get('resume')
#         job_desc = args.get('job_description') or ""
#         job_skills = args.get('required_skills') or ""
#         required_skills = [s.strip().lower() for s in job_skills.split(",") if s.strip()] if job_skills else []

#         if not f:
#             return {"error": "Resume file missing"}, 400

#         tmp_path = os.path.join(os.getenv("TEMP", "/tmp"), f.filename)
#         f.save(tmp_path)

#         # Extract text & skills
#         resume_text = extract_text_from_file(tmp_path)
#         found_skills = extract_skills_from_text(resume_text, CANONICAL_SKILLS)
#         sem = embedder.semantic_similarity(job_desc, resume_text)
#         matched = set(required_skills).intersection(found_skills)
#         skill_cov = (len(matched) / len(required_skills)) if required_skills else 0.0
#         experience_fit = 1.0
#         final = compute_combined_score(sem, skill_cov, experience_fit)
#         top_pairs = top_matching_sentences(job_desc, resume_text, embedder.model, top_k=5)

#         # Persist resume
#         r = Resume(filename=f.filename, text=resume_text)
#         db.session.add(r)
#         db.session.commit()

#         return {
#             "final_score": final,
#             "semantic": sem,
#             "skill_coverage": skill_cov,
#             "found_skills": sorted(list(found_skills)),
#             "matched_skills": sorted(list(matched)),
#             "missing_skills": [s for s in required_skills if s not in matched],
#             "top_matches": top_pairs
#         }, 200

#     def get(self):
#         """Test endpoint to see if API is running"""
#         return {"message": "API is alive! Use POST to /api/score to score resumes."}, 200

# if __name__ == "__main__":
#     app.run(debug=True, port=5000)

# import os
# from flask import Flask, request
# from flask_sqlalchemy import SQLAlchemy
# from flask_cors import CORS
# from flask_restx import Api, Resource, fields, reqparse
# from werkzeug.datastructures import FileStorage

# # Import utils
# from extract import extract_text_from_file
# from skills import load_canonical_skills, extract_skills_from_text
# from embeddings import EmbeddingService
# from scoring import compute_combined_score, top_matching_sentences

# # Flask app
# app = Flask(__name__)
# CORS(app)

# # Swagger API
# api = Api(app, version="1.0", title="ATS Resume Checker API",
#           description="Upload a resume and get a score against a job description")

# # DB config
# DB_USER = os.getenv("DB_USER", "root")
# DB_PASS = os.getenv("DB_PASS", "root")
# DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
# DB_NAME = os.getenv("DB_NAME", "ats")
# app.config["SQLALCHEMY_DATABASE_URI"] = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}"
# app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
# db = SQLAlchemy(app)

# # Resume table
# class Resume(db.Model):
#     __tablename__ = "resumes"
#     id = db.Column(db.Integer, primary_key=True)
#     filename = db.Column(db.String(255))
#     text = db.Column(db.Text)
#     created_at = db.Column(db.DateTime, server_default=db.func.now())

# with app.app_context():
#     db.create_all()

# # Load resources
# SKILLS_FILE = os.path.join(os.path.dirname(__file__), "data", "skills.txt")
# CANONICAL_SKILLS = load_canonical_skills(SKILLS_FILE)
# embedder = EmbeddingService(model_name="all-MiniLM-L6-v2")

# # Swagger parser for file + form
# upload_parser = reqparse.RequestParser()
# upload_parser.add_argument(
#     'resume',
#     location='files',
#     type=FileStorage,
#     required=True,
#     help='Resume file is required'
# )
# upload_parser.add_argument(
#     'job_description',
#     location='form',
#     type=str,
#     required=True,
#     help='Job description is required'
# )
# upload_parser.add_argument(
#     'required_skills',
#     location='form',
#     type=str,
#     required=False,
#     help='Comma separated skills'
# )

# @api.route('/api/score')
# class ScoreResume(Resource):
#     @api.expect(upload_parser)
#     def post(self):
#         """Score a resume against a job description"""
#         args = upload_parser.parse_args()
#         f = args.get('resume')
#         job_desc = args.get('job_description', "")
#         job_skills = args.get('required_skills', "")
#         required_skills = [s.strip().lower() for s in job_skills.split(",") if s.strip()] if job_skills else []

#         if not f:
#             return {"error": "Resume file missing"}, 400

#         # Save temporary file
#         tmp_path = os.path.join(os.getenv("TEMP", "/tmp"), f.filename)
#         f.save(tmp_path)

#         # Extract text & skills
#         resume_text = extract_text_from_file(tmp_path)
#         found_skills = extract_skills_from_text(resume_text, CANONICAL_SKILLS)
#         sem = embedder.semantic_similarity(job_desc, resume_text)
#         matched = set(required_skills).intersection(found_skills)
#         skill_cov = (len(matched) / len(required_skills)) if required_skills else 0.0
#         experience_fit = 1.0
#         final = compute_combined_score(sem, skill_cov, experience_fit)
#         top_pairs = top_matching_sentences(job_desc, resume_text, embedder.model, top_k=5)

#         # Persist resume
#         r = Resume(filename=f.filename, text=resume_text)
#         db.session.add(r)
#         db.session.commit()

#         return {
#             "final_score": final,
#             "semantic": sem,
#             "skill_coverage": skill_cov,
#             "found_skills": sorted(list(found_skills)),
#             "matched_skills": sorted(list(matched)),
#             "missing_skills": [s for s in required_skills if s not in matched],
#             "top_matches": top_pairs
#         }, 200

#     def get(self):
#         """Test endpoint"""
#         return {"message": "API is alive! POST to /api/score to score resumes."}, 200

# if __name__ == "__main__":
#     app.run(debug=True, port=5000)

# import os
# from flask import Flask
# from flask_sqlalchemy import SQLAlchemy
# from flask_cors import CORS
# from flask_restx import Api, Resource, reqparse
# from werkzeug.datastructures import FileStorage

# # Import utils
# from extract import extract_text_from_file
# from skills import load_canonical_skills, extract_skills_from_text
# from embeddings import EmbeddingService
# from scoring import compute_combined_score, top_matching_sentences, calculate_experience_fit

# # Flask app
# app = Flask(__name__)
# CORS(app)

# # Swagger API
# api = Api(app, version="1.0", title="ATS Resume Checker API",
#           description="Upload a resume and get a score against a job description")

# # DB config
# DB_USER = os.getenv("DB_USER", "root")
# DB_PASS = os.getenv("DB_PASS", "root")
# DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
# DB_NAME = os.getenv("DB_NAME", "ats")
# app.config["SQLALCHEMY_DATABASE_URI"] = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}"
# app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
# db = SQLAlchemy(app)

# # Resume table
# class Resume(db.Model):
#     __tablename__ = "resumes"
#     id = db.Column(db.Integer, primary_key=True)
#     filename = db.Column(db.String(255))
#     text = db.Column(db.Text)
#     created_at = db.Column(db.DateTime, server_default=db.func.now())

# with app.app_context():
#     db.create_all()

# # Load resources
# SKILLS_FILE = os.path.join(os.path.dirname(__file__), "data", "skills.txt")
# CANONICAL_SKILLS = load_canonical_skills(SKILLS_FILE)
# embedder = EmbeddingService(model_name="all-MiniLM-L6-v2")

# # Swagger parser
# upload_parser = reqparse.RequestParser()
# upload_parser.add_argument(
#     'resume',
#     location='files',
#     type=FileStorage,
#     required=True,
#     help='Resume file is required'
# )
# upload_parser.add_argument(
#     'job_description',
#     location='form',
#     type=str,
#     required=True,
#     help='Job description is required'
# )
# upload_parser.add_argument(
#     'required_skills',
#     location='form',
#     type=str,
#     required=False,
#     help='Comma separated skills'
# )

# @api.route('/api/score')
# class ScoreResume(Resource):
#     @api.expect(upload_parser)
#     def post(self):
#         """Score a resume against a job description"""
#         args = upload_parser.parse_args()
#         f = args.get('resume')
#         job_desc = args.get('job_description', "")
#         job_skills = args.get('required_skills', "")
#         required_skills = [s.strip().lower() for s in job_skills.split(",") if s.strip()] if job_skills else []

#         if not f:
#             return {"error": "Resume file missing"}, 400

#         # Save temporary file
#         tmp_path = os.path.join(os.getenv("TEMP", "/tmp"), f.filename)
#         f.save(tmp_path)

#         # Extract text & skills
#         resume_text = extract_text_from_file(tmp_path)
#         found_skills = extract_skills_from_text(resume_text, CANONICAL_SKILLS)

#         # Semantic similarity
#         sem = embedder.semantic_similarity(job_desc, resume_text)

#         # Skill coverage
#         matched = set(required_skills).intersection(found_skills)
#         skill_cov = (len(matched) / len(required_skills)) if required_skills else 0.0

#         # Experience fit using regex
#         experience_fit = calculate_experience_fit(resume_text)

#         # Final ATS score
#         final = compute_combined_score(sem, skill_cov, experience_fit)

#         # Top matching sentences
#         top_pairs = top_matching_sentences(job_desc, resume_text, embedder.model, top_k=5)

#         # Persist resume
#         r = Resume(filename=f.filename, text=resume_text)
#         db.session.add(r)
#         db.session.commit()

#         return {
#             "final_score": final,
#             "semantic": sem,
#             "skill_coverage": skill_cov,
#             "experience_fit": experience_fit,
#             "found_skills": sorted(list(found_skills)),
#             "matched_skills": sorted(list(matched)),
#             "missing_skills": [s for s in required_skills if s not in matched],
#             "top_matches": top_pairs
#         }, 200

#     def get(self):
#         """Test endpoint"""
#         return {"message": "API is alive! POST to /api/score to score resumes."}, 200

# if __name__ == "__main__":
#     app.run(debug=True, port=5000)

# from here new code starts

# import os
# from flask import Flask
# from flask_sqlalchemy import SQLAlchemy
# from flask_cors import CORS
# from flask_restx import Api, Resource, reqparse
# from werkzeug.datastructures import FileStorage

# # Import utils
# from extract import extract_text_from_file
# from skills import load_canonical_skills, extract_skills_from_text
# from embeddings import EmbeddingService
# from scoring import compute_combined_score, top_matching_sentences, calculate_experience_fit

# # Flask app
# app = Flask(__name__)
# CORS(app)

# # Swagger API
# api = Api(app, version="1.0", title="ATS Resume Checker API",
#           description="Upload a resume and get a score against a job description")

# # Database configuration
# DB_USER = os.getenv("DB_USER", "root")
# DB_PASS = os.getenv("DB_PASS", "root")
# DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
# DB_NAME = os.getenv("DB_NAME", "ats")
# app.config["SQLALCHEMY_DATABASE_URI"] = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}"
# app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
# db = SQLAlchemy(app)

# # Resume table
# class Resume(db.Model):
#     __tablename__ = "resumes"
#     id = db.Column(db.Integer, primary_key=True)
#     filename = db.Column(db.String(255))
#     text = db.Column(db.Text)
#     created_at = db.Column(db.DateTime, server_default=db.func.now())

# # Create tables
# with app.app_context():
#     db.create_all()

# # Load skills and embedding model
# SKILLS_FILE = os.path.join(os.path.dirname(__file__), "data", "skills.txt")
# CANONICAL_SKILLS = load_canonical_skills(SKILLS_FILE)
# embedder = EmbeddingService(model_name="all-MiniLM-L6-v2")

# # Swagger request parser
# upload_parser = reqparse.RequestParser()
# upload_parser.add_argument('resume', location='files', type=FileStorage, required=True, help='Resume file is required')
# upload_parser.add_argument('job_description', location='form', type=str, required=True, help='Job description is required')
# upload_parser.add_argument('required_skills', location='form', type=str, required=False, help='Comma separated skills')

# @api.route('/api/score')
# class ScoreResume(Resource):
#     @api.expect(upload_parser)
#     def post(self):
#         """Score a resume against a job description"""
#         args = upload_parser.parse_args()
#         f = args.get('resume')
#         job_desc = args.get('job_description', "")
#         job_skills = args.get('required_skills', "")
#         required_skills = [s.strip().lower() for s in job_skills.split(",") if s.strip()] if job_skills else []

#         if not f:
#             return {"error": "Resume file missing"}, 400

#         # Save resume temporarily
#         tmp_path = os.path.join(os.getenv("TEMP", "/tmp"), f.filename)
#         f.save(tmp_path)

#         # Extract text & skills
#         resume_text = extract_text_from_file(tmp_path)
#         found_skills = extract_skills_from_text(resume_text, CANONICAL_SKILLS)

#         # Semantic similarity
#         sem = embedder.semantic_similarity(job_desc, resume_text)

#         # Skill coverage
#         matched = set(required_skills).intersection(found_skills)
#         skill_cov = (len(matched) / len(required_skills)) if required_skills else 0.0

#         # Experience fit
#         experience_fit = calculate_experience_fit(resume_text)

#         # Final ATS score: force 0 if irrelevant
#         final = compute_combined_score(sem, skill_cov, experience_fit)

#         # Top matching sentences: only meaningful matches above threshold
#         top_pairs = top_matching_sentences(job_desc, resume_text, embedder.model, top_k=5)

#         # Persist resume in DB
#         r = Resume(filename=f.filename, text=resume_text)
#         db.session.add(r)
#         db.session.commit()

#         return {
#             "final_score": final,
#             "semantic": sem,
#             "skill_coverage": skill_cov,
#             "experience_fit": experience_fit,
#             "found_skills": sorted(list(found_skills)),
#             "matched_skills": sorted(list(matched)),
#             "missing_skills": [s for s in required_skills if s not in matched],
#             "top_matches": top_pairs
#         }, 200

#     def get(self):
#         """Test endpoint"""
#         return {"message": "API is alive! POST to /api/score to score resumes."}, 200

# if __name__ == "__main__":
#     app.run(debug=True, port=5000)

import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_restx import Api, Resource, reqparse
from werkzeug.datastructures import FileStorage

# Import utils
from extract import extract_text_from_file
from skills import load_canonical_skills, extract_skills_from_text
from embeddings import EmbeddingService
from scoring import compute_combined_score, top_matching_sentences, calculate_experience_fit

# Flask app
app = Flask(__name__)
CORS(app)

# Swagger API
api = Api(app, version="1.0", title="ATS Resume Checker API",
          description="Upload a resume and get a score against a job description")

# DB config
DB_USER = os.getenv("DB_USER", "root")
DB_PASS = os.getenv("DB_PASS", "root")
DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_NAME = os.getenv("DB_NAME", "ats")
app.config["SQLALCHEMY_DATABASE_URI"] = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

# Resume table
class Resume(db.Model):
    __tablename__ = "resumes"
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(255))
    text = db.Column(db.Text)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

with app.app_context():
    db.create_all()

# Load resources
SKILLS_FILE = os.path.join(os.path.dirname(__file__), "data", "skills.txt")
CANONICAL_SKILLS = load_canonical_skills(SKILLS_FILE)
embedder = EmbeddingService(model_name="all-MiniLM-L6-v2")

# Swagger parser
upload_parser = reqparse.RequestParser()
upload_parser.add_argument(
    'resume',
    location='files',
    type=FileStorage,
    required=True,
    help='Resume file is required'
)
upload_parser.add_argument(
    'job_description',
    location='form',
    type=str,
    required=True,
    help='Job description is required'
)
upload_parser.add_argument(
    'required_skills',
    location='form',
    type=str,
    required=False,
    help='Comma separated skills'
)

@api.route('/api/score')
class ScoreResume(Resource):
    @api.expect(upload_parser)
    def post(self):
        """Score a resume against a job description"""
        args = upload_parser.parse_args()
        f = args.get('resume')
        job_desc = args.get('job_description', "")
        job_skills = args.get('required_skills', "")
        required_skills = [s.strip().lower() for s in job_skills.split(",") if s.strip()] if job_skills else []

        if not f:
            return {"error": "Resume file missing"}, 400

        # Save temporary file
        tmp_path = os.path.join(os.getenv("TEMP", "/tmp"), f.filename)
        f.save(tmp_path)

        # Extract text & skills
        resume_text = extract_text_from_file(tmp_path)
        found_skills = extract_skills_from_text(resume_text, CANONICAL_SKILLS)

        # Semantic similarity
        sem = embedder.semantic_similarity(job_desc, resume_text)

        # Skill coverage
        matched = set(required_skills).intersection(found_skills)
        skill_cov = (len(matched) / len(required_skills)) if required_skills else 0.0

        # Experience fit
        experience_fit = calculate_experience_fit(resume_text)

        # Final ATS score using updated logic (0% if irrelevant)
        final_score = compute_combined_score(sem, skill_cov, experience_fit)

        # Top matching sentences
        top_pairs = top_matching_sentences(job_desc, resume_text, embedder.model, top_k=5)

        # Persist resume
        r = Resume(filename=f.filename, text=resume_text)
        db.session.add(r)
        db.session.commit()

        return {
            "final_score": final_score,
            "semantic": sem,
            "skill_coverage": skill_cov,
            "experience_fit": experience_fit,
            "found_skills": sorted(list(found_skills)),
            "matched_skills": sorted(list(matched)),
            "missing_skills": [s for s in required_skills if s not in matched],
            "top_matches": top_pairs
        }, 200

    def get(self):
        """Test endpoint"""
        return {"message": "API is alive! POST to /api/score to score resumes."}, 200

if __name__ == "__main__":
    app.run(debug=True, port=5000)
