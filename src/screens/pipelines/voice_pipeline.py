import numpy as np
import io
import librosa
import streamlit as st
import torch
import torch.nn as nn


class VoiceEncoder(nn.Module):
    def __init__(self):
        super().__init__()
        self.lstm = nn.LSTM(40, 256, 3, batch_first=True)
        self.linear = nn.Linear(256, 256)
        self.relu = nn.ReLU()

    def forward(self, mels):
        _, (hidden, _) = self.lstm(mels)
        embeds = self.relu(self.linear(hidden[-1]))
        embeds = embeds / (embeds.norm(dim=-1, keepdim=True) + 1e-5)
        return embeds

    def embed_utterance(self, wav, sr=16000):
        mel = self._wav_to_mel(wav, sr)
        mel_tensor = torch.FloatTensor(mel).unsqueeze(0)
        with torch.no_grad():
            embed = self(mel_tensor)
        return embed.squeeze().numpy()

    def _wav_to_mel(self, wav, sr=16000):
        mel = librosa.feature.melspectrogram(
            y=wav, sr=sr, n_mels=40,
            hop_length=160, win_length=400
        )
        mel_db = librosa.power_to_db(mel, ref=np.max)
        mel_norm = (mel_db + 80) / 80
        return mel_norm.T


def preprocess_wav(wav):
    if not isinstance(wav, np.ndarray):
        wav = np.array(wav, dtype=np.float32)
    else:
        wav = wav.astype(np.float32)
    if np.abs(wav).max() > 1.0:
        wav = wav / 32768.0
    return wav


@st.cache_resource
def load_voice_encoder():
    return VoiceEncoder()


def get_voice_embedding(audio_bytes):
    try:
        encoder = load_voice_encoder()
        audio, sr = librosa.load(io.BytesIO(audio_bytes), sr=16000)
        wav = preprocess_wav(audio)
        embedding = encoder.embed_utterance(wav)
        return embedding.tolist()
    except Exception as e:
        st.error(f"Voice recognition error: {e}")
        return None


def identity_speaker(new_embedding, candidates_dict, threshold=0.65):
    if new_embedding is None or not candidates_dict:
        return None, 0.0

    best_sid = None
    best_score = -1.0

    for sid, stored_embedding in candidates_dict.items():
        if stored_embedding is None:
            continue
        stored_embedding = np.array(stored_embedding)
        new_emb = np.array(new_embedding)
        similarity = np.dot(new_emb, stored_embedding) / (
            np.linalg.norm(new_emb) * np.linalg.norm(stored_embedding)
        )
        if similarity > best_score:
            best_score = similarity
            best_sid = sid

    if best_score >= threshold:
        return best_sid, float(best_score)
    return None, float(best_score)


def process_bulk_audio(audio_bytes, candidates_dict, threshold=0.65):
    try:
        encoder = load_voice_encoder()
        audio, sr = librosa.load(io.BytesIO(audio_bytes), sr=16000)
        segments = librosa.effects.split(audio, top_db=30)
        identified_results = {}

        for start, end in segments:
            if (end - start) < (sr * 0.5):
                continue
            segment_audio = audio[start:end]
            wav = preprocess_wav(segment_audio)
            embedding = encoder.embed_utterance(wav)
            sid, score = identity_speaker(embedding, candidates_dict, threshold)
            if sid:
                if sid not in identified_results or score > identified_results[sid]:
                    identified_results[sid] = score

        return identified_results
    except Exception as e:
        st.error(f"Bulk process error: {e}")
        return {}




# from resemblyzer import VoiceEncoder, preprocess_wav
# import numpy as np
# import io
# import librosa
# import streamlit as st


# @st.cache_resource
# def load_voice_encoder():
#     return VoiceEncoder()


# def get_voice_embedding(audio_bytes):
#     try:
#         encoder = load_voice_encoder()


#         audio, sr = librosa.load(
#             io.BytesIO(audio_bytes),
#             sr=16000
#         )

#         wav = preprocess_wav(audio)

#         embedding = encoder.embed_utterance(wav)

#         return embedding.tolist()

#     except Exception as e:
#         st.error(f"Voice recognition error: {e}")
#         return None


# def identity_speaker(
#     new_embedding,
#     candidates_dict,
#     threshold=0.65
# ):
#     if new_embedding is None or not candidates_dict:
#         return None, 0.0

#     best_sid = None
#     best_score = -1.0

#     for sid, stored_embedding in candidates_dict.items():

#         if stored_embedding is None:
#             continue

#         stored_embedding = np.array(stored_embedding)

#         similarity = np.dot(
#             new_embedding,
#             stored_embedding
#         ) / (
#             np.linalg.norm(new_embedding) *
#             np.linalg.norm(stored_embedding)
#         )

#         if similarity > best_score:
#             best_score = similarity
#             best_sid = sid

#     if best_score >= threshold:
#         return best_sid, float(best_score)

#     return None, float(best_score)


# def process_bulk_audio(
#     audio_bytes,
#     candidates_dict,
#     threshold=0.65
# ):
#     try:

#         encoder = load_voice_encoder()

#         audio, sr = librosa.load(
#             io.BytesIO(audio_bytes),
#             sr=16000
#         )

#         segments = librosa.effects.split(
#             audio,
#             top_db=30
#         )

#         identified_results = {}

#         for start, end in segments:

#             if (end - start) < (sr * 0.5):
#                 continue

#             segment_audio = audio[start:end]

#             wav = preprocess_wav(
#                 segment_audio
#             )

#             embedding = encoder.embed_utterance(
#                 wav
#             )

#             sid, score = identity_speaker(
#                 embedding,
#                 candidates_dict,
#                 threshold
#             )

#             if sid:

#                 if (
#                     sid not in identified_results
#                     or
#                     score > identified_results[sid]
#                 ):
#                     identified_results[sid] = score

#         return identified_results

#     except Exception as e:
#         st.error(
#             f"Bulk process error: {e}"
#         )
#         return {}






# import numpy as np
# import io
# import librosa
# import streamlit as st
# import torch
# import torch.nn as nn


# # Resemblyzer ka replacement — webrtcvad bilkul nahi use hoga
# class VoiceEncoder(nn.Module):
#     def __init__(self):
#         super().__init__()
#         self.lstm = nn.LSTM(40, 256, 3, batch_first=True)
#         self.linear = nn.Linear(256, 256)
#         self.relu = nn.ReLU()

#     def forward(self, mels):
#         _, (hidden, _) = self.lstm(mels)
#         embeds = self.relu(self.linear(hidden[-1]))
#         embeds = embeds / (embeds.norm(dim=-1, keepdim=True) + 1e-5)
#         return embeds

#     def embed_utterance(self, wav, sr=16000):
#         mel = self._wav_to_mel(wav, sr)
#         mel_tensor = torch.FloatTensor(mel).unsqueeze(0)
#         with torch.no_grad():
#             embed = self(mel_tensor)
#         return embed.squeeze().numpy()

#     def _wav_to_mel(self, wav, sr=16000):
#         mel = librosa.feature.melspectrogram(
#             y=wav, sr=sr, n_mels=40,
#             hop_length=160, win_length=400
#         )
#         mel_db = librosa.power_to_db(mel, ref=np.max)
#         mel_norm = (mel_db + 80) / 80
#         return mel_norm.T


# def preprocess_wav(wav):
#     if not isinstance(wav, np.ndarray):
#         wav = np.array(wav, dtype=np.float32)
#     else:
#         wav = wav.astype(np.float32)
#     if np.abs(wav).max() > 1.0:
#         wav = wav / 32768.0
#     return wav


# @st.cache_resource
# def load_voice_encoder():
#     return VoiceEncoder()


# def get_voice_embedding(audio_bytes):
#     try:
#         encoder = load_voice_encoder()

#         audio, sr = librosa.load(
#             io.BytesIO(audio_bytes),
#             sr=16000
#         )

#         wav = preprocess_wav(audio)
#         embedding = encoder.embed_utterance(wav)
#         return embedding.tolist()

#     except Exception as e:
#         st.error(f"Voice recognition error: {e}")
#         return None


# def identity_speaker(new_embedding, candidates_dict, threshold=0.65):
#     if new_embedding is None or not candidates_dict:
#         return None, 0.0

#     best_sid = None
#     best_score = -1.0

#     for sid, stored_embedding in candidates_dict.items():
#         if stored_embedding is None:
#             continue

#         stored_embedding = np.array(stored_embedding)
#         new_emb = np.array(new_embedding)

#         similarity = np.dot(new_emb, stored_embedding) / (
#             np.linalg.norm(new_emb) * np.linalg.norm(stored_embedding)
#         )

#         if similarity > best_score:
#             best_score = similarity
#             best_sid = sid

#     if best_score >= threshold:
#         return best_sid, float(best_score)

#     return None, float(best_score)


# def process_bulk_audio(audio_bytes, candidates_dict, threshold=0.65):
#     try:
#         encoder = load_voice_encoder()

#         audio, sr = librosa.load(
#             io.BytesIO(audio_bytes),
#             sr=16000
#         )

#         segments = librosa.effects.split(audio, top_db=30)
#         identified_results = {}

#         for start, end in segments:
#             if (end - start) < (sr * 0.5):
#                 continue

#             segment_audio = audio[start:end]
#             wav = preprocess_wav(segment_audio)
#             embedding = encoder.embed_utterance(wav)

#             sid, score = identity_speaker(
#                 embedding, candidates_dict, threshold
#             )

#             if sid:
#                 if sid not in identified_results or score > identified_results[sid]:
#                     identified_results[sid] = score

#         return identified_results

#     except Exception as e:
#         st.error(f"Bulk process error: {e}")
#         return {}
