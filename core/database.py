"""
DATABASE
SQLite database for storing audio analysis results
"""

import sqlite3
import json
import os
from datetime import datetime
from typing import Dict, List, Optional
import numpy as np


class AudioDatabase:
    def __init__(self, db_path: str = 'data/audio_analysis.db'):
        self.db_path = db_path
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.init_db()
    
    def init_db(self):
        """Initialize database tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Main analysis table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS audio_analysis (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                duration REAL,
                sample_rate INTEGER,
                
                -- Time features
                rms_mean REAL,
                dynamic_range REAL,
                crest_factor REAL,
                
                -- Frequency features
                f0_mean REAL,
                f0_std REAL,
                f0_range REAL,
                harmonic_ratio REAL,
                
                -- Spectral features
                spectral_centroid_mean REAL,
                spectral_bandwidth_mean REAL,
                spectral_rolloff_mean REAL,
                spectral_flatness_mean REAL,
                spectral_contrast_mean REAL,
                
                -- Temporal features
                tempo REAL,
                onset_rate REAL,
                num_onsets INTEGER,
                
                -- Articulation features
                spectral_clarity REAL,
                hnr REAL,
                articulation_score INTEGER,
                
                -- Attack features
                attack_type TEXT,
                compression_signs INTEGER,
                natural_signs INTEGER,
                
                -- Chunk analysis
                num_chunks INTEGER,
                num_pauses INTEGER,
                pause_ratio REAL,
                compressed_chunks INTEGER,
                
                -- Labels (JSON)
                labels_json TEXT,
                tags_json TEXT,
                
                -- Full features (JSON for reference)
                features_json TEXT
            )
        ''')
        
        # Chunk analysis table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS chunk_analysis (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                analysis_id INTEGER,
                chunk_index INTEGER,
                start_time REAL,
                end_time REAL,
                duration REAL,
                
                -- Features
                dynamic_range REAL,
                crest_factor REAL,
                rms_mean REAL,
                f0_mean REAL,
                f0_std REAL,
                onset_rate REAL,
                
                -- Labels
                is_compressed BOOLEAN,
                compression_label TEXT,
                speed_label TEXT,
                
                -- Attack pattern
                attack_type TEXT,
                rms_start REAL,
                rms_mid REAL,
                rms_end REAL,
                
                FOREIGN KEY (analysis_id) REFERENCES audio_analysis(id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def save_analysis(self, filename: str, features: Dict, labels: Dict, 
                      tags: List[str], chunks_data: List[Dict] = None) -> int:
        """Save analysis results to database"""
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Convert numpy arrays to lists for JSON serialization
        features_clean = self._clean_features_for_json(features)
        
        cursor.execute('''
            INSERT INTO audio_analysis (
                filename, duration, sample_rate,
                rms_mean, dynamic_range, crest_factor,
                f0_mean, f0_std, f0_range, harmonic_ratio,
                spectral_centroid_mean, spectral_bandwidth_mean,
                spectral_rolloff_mean, spectral_flatness_mean, spectral_contrast_mean,
                tempo, onset_rate, num_onsets,
                spectral_clarity, hnr, articulation_score,
                attack_type, compression_signs, natural_signs,
                num_chunks, num_pauses, pause_ratio, compressed_chunks,
                labels_json, tags_json, features_json
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            filename,
            features.get('duration', 0),
            features.get('sample_rate', 0),
            features.get('rms_mean', 0),
            features.get('dynamic_range', 0),
            features.get('crest_factor', 0),
            features.get('f0_mean', 0),
            features.get('f0_std', 0),
            features.get('f0_range', 0),
            features.get('harmonic_ratio', 0),
            features.get('spectral_centroid_mean', 0),
            features.get('spectral_bandwidth_mean', 0),
            features.get('spectral_rolloff_mean', 0),
            features.get('spectral_flatness_mean', 0),
            features.get('spectral_contrast_mean', 0),
            features.get('tempo', 0),
            features.get('onset_rate', 0),
            features.get('num_onsets', 0),
            features.get('spectral_clarity', 0),
            features.get('hnr', 0),
            features.get('articulation_score', 0),
            features.get('attack_type', ''),
            features.get('compression_signs', 0),
            features.get('natural_signs', 0),
            features.get('num_chunks', 1),
            features.get('num_pauses', 0),
            features.get('pause_ratio', 0),
            features.get('compressed_chunks', 0),
            json.dumps(labels),
            json.dumps(tags),
            json.dumps(features_clean)
        ))
        
        analysis_id = cursor.lastrowid
        
        # Save chunk data if available
        if chunks_data:
            for chunk in chunks_data:
                cursor.execute('''
                    INSERT INTO chunk_analysis (
                        analysis_id, chunk_index, start_time, end_time, duration,
                        dynamic_range, crest_factor, rms_mean, f0_mean, f0_std, onset_rate,
                        is_compressed, compression_label, speed_label,
                        attack_type, rms_start, rms_mid, rms_end
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    analysis_id,
                    chunk.get('index', 0),
                    chunk.get('start_time', 0),
                    chunk.get('end_time', 0),
                    chunk.get('duration', 0),
                    chunk.get('dynamic_range', 0),
                    chunk.get('crest_factor', 0),
                    chunk.get('rms_mean', 0),
                    chunk.get('f0_mean', 0),
                    chunk.get('f0_std', 0),
                    chunk.get('onset_rate', 0),
                    chunk.get('is_compressed', False),
                    chunk.get('compression_label', ''),
                    chunk.get('speed_label', ''),
                    chunk.get('attack_type', ''),
                    chunk.get('rms_start', 0),
                    chunk.get('rms_mid', 0),
                    chunk.get('rms_end', 0)
                ))
        
        conn.commit()
        conn.close()
        
        return analysis_id
    
    def get_analysis(self, analysis_id: int) -> Optional[Dict]:
        """Get analysis by ID"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM audio_analysis WHERE id = ?', (analysis_id,))
        row = cursor.fetchone()
        
        if row:
            result = dict(row)
            result['labels'] = json.loads(result['labels_json'])
            result['tags'] = json.loads(result['tags_json'])
            result['features'] = json.loads(result['features_json'])
            
            # Get chunks
            cursor.execute('SELECT * FROM chunk_analysis WHERE analysis_id = ?', (analysis_id,))
            result['chunks'] = [dict(r) for r in cursor.fetchall()]
            
            conn.close()
            return result
        
        conn.close()
        return None
    
    def get_all_analyses(self, limit: int = 100) -> List[Dict]:
        """Get all analyses"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, filename, created_at, duration, 
                   dynamic_range, onset_rate, f0_mean, f0_std,
                   articulation_score, num_chunks, compressed_chunks,
                   tags_json
            FROM audio_analysis 
            ORDER BY created_at DESC 
            LIMIT ?
        ''', (limit,))
        
        results = []
        for row in cursor.fetchall():
            r = dict(row)
            r['tags'] = json.loads(r['tags_json'])
            results.append(r)
        
        conn.close()
        return results
    
    def delete_analysis(self, analysis_id: int):
        """Delete analysis by ID"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM chunk_analysis WHERE analysis_id = ?', (analysis_id,))
        cursor.execute('DELETE FROM audio_analysis WHERE id = ?', (analysis_id,))
        
        conn.commit()
        conn.close()
    
    def clear_all(self):
        """Clear all data"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM chunk_analysis')
        cursor.execute('DELETE FROM audio_analysis')
        
        conn.commit()
        conn.close()
    
    def _clean_features_for_json(self, features: Dict) -> Dict:
        """Convert numpy arrays to lists for JSON serialization"""
        clean = {}
        for key, value in features.items():
            if isinstance(value, np.ndarray):
                # Skip large arrays, only keep scalar stats
                if value.size > 100:
                    continue
                clean[key] = value.tolist()
            elif isinstance(value, (np.float32, np.float64)):
                clean[key] = float(value)
            elif isinstance(value, (np.int32, np.int64)):
                clean[key] = int(value)
            elif isinstance(value, dict):
                clean[key] = self._clean_features_for_json(value)
            else:
                clean[key] = value
        return clean
