// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract TransactionDemo {

    uint public balance;

    event Deposit(address indexed sender, uint amount);

    function deposit() public payable {
        balance += msg.value;
        emit Deposit(msg.sender, msg.value);
    }

    function getBalance() public view returns(uint) {
        return balance;
    }
}