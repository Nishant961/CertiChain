// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract CertificateVerification {
    struct Certificate {
        string certificateId;
        string certificateHash;
        bool isValid;
        uint256 issuedAt;
    }

    mapping(string => Certificate) private certificates;
    address public immutable admin;

    event CertificateIssued(string certificateId, string certificateHash, uint256 issuedAt);
    event CertificateRevoked(string certificateId);

    modifier onlyAdmin() {
        require(msg.sender == admin, "Only admin can perform this action");
        _;
    }

    constructor() { admin = msg.sender; }

    function issueCertificate(string calldata certificateId, string calldata certificateHash) external onlyAdmin {
        require(bytes(certificateId).length > 0, "Certificate ID required");
        require(bytes(certificateHash).length == 64, "Invalid SHA-256 hash");
        require(bytes(certificates[certificateId].certificateId).length == 0, "Certificate already exists");
        certificates[certificateId] = Certificate(certificateId, certificateHash, true, block.timestamp);
        emit CertificateIssued(certificateId, certificateHash, block.timestamp);
    }

    function verifyCertificate(string calldata certificateId, string calldata certificateHash) external view returns (bool) {
        Certificate memory cert = certificates[certificateId];
        return cert.isValid && keccak256(bytes(cert.certificateHash)) == keccak256(bytes(certificateHash));
    }

    function revokeCertificate(string calldata certificateId) external onlyAdmin {
        require(bytes(certificates[certificateId].certificateId).length > 0, "Certificate not found");
        require(certificates[certificateId].isValid, "Already revoked");
        certificates[certificateId].isValid = false;
        emit CertificateRevoked(certificateId);
    }

    function getCertificate(string calldata certificateId) external view returns (string memory, string memory, bool, uint256) {
        Certificate memory cert = certificates[certificateId];
        return (cert.certificateId, cert.certificateHash, cert.isValid, cert.issuedAt);
    }
}
