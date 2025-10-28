// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "forge-std/Script.sol";
import "../contracts/ManifestRegistry.sol";
import "../contracts/IncentiveContract.sol";
import "../contracts/AdaptiveEnsemble.sol";

contract Deploy is Script {
    function run() external {
        // This is a helper command that tells Foundry to start broadcasting transactions
        vm.startBroadcast();

        // Deploy all contracts
        ManifestRegistry registry = new ManifestRegistry();
        IncentiveContract incentive = new IncentiveContract();
        AdaptiveEnsemble ensemble = new AdaptiveEnsemble();
        
        // Stop broadcasting transactions
        vm.stopBroadcast();
        
        // Log deployed addresses
        console.log("ManifestRegistry deployed at:", address(registry));
        console.log("IncentiveContract deployed at:", address(incentive));
        console.log("AdaptiveEnsemble deployed at:", address(ensemble));
    }
}
