// SPDX-License-Identifier: MIT
pragma solidity ^0.8.19;

import "../lib/openzeppelin-contracts/contracts/token/ERC721/ERC721.sol";
import "../lib/openzeppelin-contracts/contracts/token/ERC721/extensions/ERC721URIStorage.sol";
import "../lib/openzeppelin-contracts/contracts/access/Ownable.sol";

//0xD76873C7c794F4Bb04Ad272AD7Fb6F305AcE8124 

contract MoodNFT is ERC721, ERC721URIStorage, Ownable {
    uint256 private _tokenIdCounter;

    enum Mood { HAPPY, SAD, ANGRY, SURPRISED, NEUTRAL }
    
    struct NFTDetails {
        uint256 tokenId;
        address owner;
        Mood mood;
        string tokenURI;
        uint256 timestamp;
    }
    
    mapping(uint256 => NFTDetails) public nftDetails;
    mapping(address => uint256[]) public userNFTs;
    mapping(Mood => string) public moodToURI;
    
    event NFTMinted(
        uint256 indexed tokenId, 
        address indexed owner, 
        Mood mood, 
        string tokenURI,
        uint256 timestamp
    );
    
    constructor() ERC721("MoodNFT", "MNFT") Ownable(msg.sender) {
        moodToURI[Mood.HAPPY] = "https://gateway.pinata.cloud/ipfs/bafybeigasjnb7gr4joyl3kvfxyi3pd4xw434ajzkcqrhaxn4anxzp6lyle";
        moodToURI[Mood.SAD] = "https://gateway.pinata.cloud/ipfs/bafkreidh5twmlr5llvhbtxmbu2qvuujowrjejsaxuy6eofn7vjqxbra32y";
        moodToURI[Mood.ANGRY] = "https://gateway.pinata.cloud/ipfs/bafkreihhn6fcatj6iybzhmhcfxjyfahrqgmfhang6tucfddjkz7croxzg4";
        moodToURI[Mood.SURPRISED] = "https://gateway.pinata.cloud/ipfs/bafkreiafumr5lyunfcq7d42syh2j4extdkzl52efujwoqu6rib25fgaxdi";
        moodToURI[Mood.NEUTRAL] = "https://gateway.pinata.cloud/ipfs/bafkreigmqgoq337kftbfcqrvtm5in6cg773r6pvdfstiqb7xnr4we5itxm";
    }
    
    function mint(address to, Mood mood) public returns (uint256) {
        uint256 tokenId = _tokenIdCounter;
        _tokenIdCounter++;
        
        string memory uri = moodToURI[mood];
        require(bytes(uri).length > 0, "URI not set for this mood");
        
        _safeMint(to, tokenId);
        _setTokenURI(tokenId, uri);
        
        nftDetails[tokenId] = NFTDetails({
            tokenId: tokenId,
            owner: to,
            mood: mood,
            tokenURI: uri,
            timestamp: block.timestamp
        });
        
        userNFTs[to].push(tokenId);
        
        emit NFTMinted(tokenId, to, mood, uri, block.timestamp);
        
        return tokenId;
    }
    
    function getNFTDetails(uint256 tokenId) public view returns (NFTDetails memory) {
        require(_ownerOf(tokenId) != address(0), "Token does not exist");
        return nftDetails[tokenId];
    }
    
    function getUserNFTs(address user) public view returns (uint256[] memory) {
        return userNFTs[user];
    }
    
    function updateMoodURI(Mood mood, string memory newURI) public onlyOwner {
        moodToURI[mood] = newURI;
    }
    
    function getTotalSupply() public view returns (uint256) {
        return _tokenIdCounter;
    }
    
    // Fixed override functions - only override tokenURI, remove _burn override
    function tokenURI(uint256 tokenId) 
        public 
        view 
        override(ERC721, ERC721URIStorage) 
        returns (string memory) 
    {
        return super.tokenURI(tokenId);
    }
    
    function supportsInterface(bytes4 interfaceId) 
        public 
        view 
        override(ERC721, ERC721URIStorage) 
        returns (bool) 
    {
        return super.supportsInterface(interfaceId);
    }
}
