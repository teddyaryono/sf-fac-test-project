import { test } from "node:test";
import assert from "node:assert/strict";
import * as mod from "./index.ts";

test("runs", () => assert.equal(mod.run(), true));
