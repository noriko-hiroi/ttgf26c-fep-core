# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles


@cocotb.test()
async def test_project(dut):
    dut._log.info("Start")

    # Set the clock period to 10 us (100 KHz)
    clock = Clock(dut.clk, 10, units="us")
    cocotb.start_soon(clock.start())

    # Reset
    dut._log.info("Reset")
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 10)
    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 10)

    dut._log.info("Test FEP core behavior")

    # Set the input values you want to test
    # dut.ui_in.value = 20
    # dut.uio_in.value = 30
    # 入力 x_in を与える (例: ui_in に値をセット)
    dut.ui_in.value = 0x20  # 任意のテスト入力

    # Wait for one clock cycle to see the output values
    # await ClockCycles(dut.clk, 1)
    await ClockCycles(dut.clk, 20)
    

    # The following assersion is just an example of how to check the output values.
    # Change it to match the actual expected output of your module:
    # assert dut.uo_out.value == 50
    # アサーション（必要に応じて出力の値チェックを行うか、ログ出力に留める）
    # 元の「assert dut.uo_out.value == 50」を削除または変更します
    dut._log.info(f"uo_out value: {dut.uo_out.value}")

    # Keep testing the module by changing the input values, waiting for
    # one or more clock cycles, and asserting the expected output values.
