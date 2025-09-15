

# 🎭 AI Mood-Based NFT Minter

<div align="center">

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![React](https://img.shields.io/badge/react-%2320232a.svg?style=for-the-badge&logo=react&logoColor=%2361DAFB)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Solidity](https://img.shields.io/badge/Solidity-%23363636.svg?style=for-the-badge&logo=solidity&logoColor=white)

Transform emotions into on-chain collectibles powered by AI + Web3.

[Live Demo](https://your-demo-link.com) • [Contract](https://etherscan.io/address/0xD76873C7c794F4Bb04Ad272AD7Fb6F305AcE8124)

</div>

---

## Overview

AI Mood-Based NFT Minter captures a face snapshot, analyzes the emotion using a Python Flask + OpenCV service, and mints an ERC-721 NFT with IPFS-hosted metadata for the detected mood. The stack includes:
- Computer Vision: OpenCV for face detection and preprocessing  
- AI API: Flask backend that returns emotion + confidence  
- Web3: Ethers.js + MetaMask for minting and reading NFTs  
- Smart Contracts: Solidity ERC-721 with mood→URI mapping  
- Storage: IPFS via Pinata for token metadata  

---

## System Architecture

```mermaid
graph TB
  subgraph "Client Layer"
    A[User Browser] --> B[React Frontend]
    B --> C[Camera API]
    B --> D[MetaMask Wallet]
  end

  subgraph "Processing Layer"
    B --> E[Flask API Server]
    E --> F[OpenCV Processing]
    F --> G[AI Emotion Detection]
  end

  subgraph "Blockchain Layer"
    D --> H[Ethereum Network]
    H --> I[Smart Contract]
    I --> J[IPFS Storage]
  end

  style A fill:#e3f2fd
  style E fill:#e8f5e8
  style I fill:#fff3e0
  style J fill:#f3e5f5
````

---

## User Flow

```mermaid
flowchart TD
  Start([Open App]) --> Connect[Connect Wallet]
  Connect --> Camera[Grant Camera Access]
  Camera --> Preview[Live Preview]
  Preview --> Detect[Detect Mood]
  Detect --> Capture[Capture Frame]
  Capture --> API[POST /detect_mood]
  API --> Found{Face Found?}
  Found -->|No| NoFace[Show 'No Face' Message]
  Found -->|Yes| Analyze[Predict Emotion + Confidence]
  Analyze --> Review[Show Result]
  Review --> Mint{Mint NFT?}
  Mint -->|No| Preview
  Mint -->|Yes| Tx[Send Mint Tx]
  Tx --> Pending[Pending Confirmation]
  Pending --> Ok{Success?}
  Ok -->|No| TxErr[Show Error]
  Ok -->|Yes| Done[NFT Minted]
  Done --> Gallery[Update Gallery]
  Gallery --> End([Finish])

  style Start fill:#e8f5e9
  style End fill:#e8f5e9
  style Done fill:#c8e6c9
  style TxErr fill:#ffcdd2
  style NoFace fill:#fff3e0
```

---

## Tech Stack

* Frontend: React 18, Ethers.js 6, WebRTC Camera API
* Backend: Python 3.10+, Flask 2.3, OpenCV 4.10, Pillow, NumPy
* Blockchain: Solidity 0.8.x, OpenZeppelin 5.x, Foundry
* Storage: IPFS (Pinata gateway links for metadata/image)

---

## Smart Contract

Deployed Address: `0xD76873C7c794F4Bb04Ad272AD7Fb6F305AcE8124`

Key interfaces:

```solidity
// Mint an NFT for the detected mood
function mint(address to, Mood mood) public returns (uint256);

// NFT details (tokenId, owner, mood, tokenURI, timestamp)
function getNFTDetails(uint256 tokenId) public view returns (NFTDetails memory);

// All token IDs for a user
function getUserNFTs(address user) public view returns (uint256[] memory);
```

Moods:

* 0 HAPPY, 1 SAD, 2 ANGRY, 3 SURPRISED, 4 NEUTRAL

---

## Project Structure

```
ai-mood-nft-minter/
├─ frontend/
│  ├─ src/
│  │  ├─ App.js
│  │  ├─ App.css
│  │  └─ contractDetails.js
│  └─ package.json
├─ ai-mooddetector/
│  ├─ mood_detector.py
│  └─ requirements.txt
└─ contract/
   └─ src/MoodNft.sol
```

---

## Setup

**Prerequisites:**

* Node.js 18+, npm
* Python 3.10+
* MetaMask installed

**Backend (Terminal 1):**

```
cd ai-mooddetector
python -m venv mood_env
# Windows: mood_env\Scripts\activate
source mood_env/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
python mood_detector.py
# Runs at http://localhost:5000
```

**Frontend (Terminal 2):**

```
cd frontend
npm install
npm start
# Opens http://localhost:3000
```

**Update frontend config (`src/contractDetails.js`):**

```js
export const CONTRACT_ADDRESS = "0xD76873C7c794F4Bb04Ad272AD7Fb6F305AcE8124";
// Ensure API URL matches backend host:
export const API_BASE_URL = "http://localhost:5000";
```

---

## API

**POST /detect\_mood**

```json
{
  "image": "data:image/jpeg;base64,/9j/4AAQSkZJRgABA..."
}
```

**Response**

```json
{
  "face_detected": true,
  "emotion": "HAPPY",
  "confidence": 0.87,
  "all_emotions": {
    "HAPPY": 0.87,
    "SAD": 0.05,
    "ANGRY": 0.03,
    "SURPRISED": 0.02,
    "NEUTRAL": 0.03
  }
}
```

**Health Check**

```
GET /health -> { "status": "healthy" }
```

---

## Tips

* Camera errors: close any other app using the webcam (Zoom, Teams, OBS) and allow permissions in browser/OS.
* CORS: Flask has `CORS(app)` enabled; keep `API_BASE_URL` pointing to the Flask host.
* Testnets: switch RPC/chain in wallet and redeploy contract if needed.

---

## License

MIT


