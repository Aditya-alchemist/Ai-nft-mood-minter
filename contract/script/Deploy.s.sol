// SPDX-License-Identifier: SEE LICENSE IN LICENSE
pragma solidity ^0.8.19;

import "forge-std/Script.sol";
import {MoodNFT} from "../src/MoodNft.sol";

contract DeployMoodNFT is Script {
    function run() external {
        vm.startBroadcast();
        new MoodNFT();
        vm.stopBroadcast();
    }
}