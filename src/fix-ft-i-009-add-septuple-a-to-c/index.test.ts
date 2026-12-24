import { test } from "node:test";
import assert from "node:assert/strict";
import * as mod from "./index.ts";

test("runs", () => assert.equal(mod.run(), true));
// ft-i-12: ft-i-base's own version of this file, so the merge round meets a conflict.
export const base = 1;
