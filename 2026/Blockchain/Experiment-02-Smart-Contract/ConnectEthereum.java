// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract Student {

    string public studentName;
    uint public studentID;

    constructor() {
        studentName = "Saranya";
        studentID = 101;
    }

    function setStudent(string memory _name, uint _id) public {
        studentName = _name;
        studentID = _id;
    }

    function getStudent() public view returns(string memory, uint) {
        return (studentName, studentID);
    }
}