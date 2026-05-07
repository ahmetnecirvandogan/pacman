# multiAgents.py
# --------------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


from util import manhattanDistance
from game import Directions
import random, util

from game import Agent
from pacman import GameState

class ReflexAgent(Agent):
    """
    A reflex agent chooses an action at each choice point by examining
    its alternatives via a state evaluation function.

    The code below is provided as a guide.  You are welcome to change
    it in any way you see fit, so long as you don't touch our method
    headers.
    """


    def getAction(self, gameState: GameState):
        """
        You do not need to change this method, but you're welcome to.

        getAction chooses among the best options according to the evaluation function.

        Just like in the previous project, getAction takes a GameState and returns
        some Directions.X for some X in the set {NORTH, SOUTH, WEST, EAST, STOP}
        """
        # Collect legal moves and successor states
        legalMoves = gameState.getLegalActions()

        # Choose one of the best actions
        scores = [self.evaluationFunction(gameState, action) for action in legalMoves]
        bestScore = max(scores)
        bestIndices = [index for index in range(len(scores)) if scores[index] == bestScore]
        chosenIndex = random.choice(bestIndices) # Pick randomly among the best

        "Add more of your code here if you want to"

        return legalMoves[chosenIndex]

    def evaluationFunction(self, currentGameState: GameState, action):
        """
        Design a better evaluation function here.

        The evaluation function takes in the current and proposed successor
        GameStates (pacman.py) and returns a number, where higher numbers are better.

        The code below extracts some useful information from the state, like the
        remaining food (newFood) and Pacman position after moving (newPos).
        newScaredTimes holds the number of moves that each ghost will remain
        scared because of Pacman having eaten a power pellet.

        Print out these variables to see what you're getting, then combine them
        to create a masterful evaluation function.
        """
        # Useful information you can extract from a GameState (pacman.py)
        successorGameState = currentGameState.generatePacmanSuccessor(action)
        newPos = successorGameState.getPacmanPosition()
        newFood = successorGameState.getFood()
        newGhostStates = successorGameState.getGhostStates()
        newScaredTimes = [ghostState.scaredTimer for ghostState in newGhostStates]

        "*** YOUR CODE HERE ***"
        score = successorGameState.getScore()

        # Distance to the closest food
        foodList = newFood.asList()
        if foodList:
            minFoodDist = min([manhattanDistance(newPos, food) for food in foodList])
            score += 1.0 / minFoodDist

        # Penalty for being too close to ghosts
        for ghostState in newGhostStates:
            ghostDist = manhattanDistance(newPos, ghostState.getPosition())
            if ghostDist < 2:
                if ghostState.scaredTimer == 0:
                    return -float('inf')
        
        return score


def scoreEvaluationFunction(currentGameState: GameState):
    """
    This default evaluation function just returns the score of the state.
    The score is the same one displayed in the Pacman GUI.

    This evaluation function is meant for use with adversarial search agents
    (not reflex agents).
    """
    return currentGameState.getScore()

class MultiAgentSearchAgent(Agent):
    """
    This class provides some common elements to all of your
    multi-agent searchers.  Any methods defined here will be available
    to the MinimaxPacmanAgent, AlphaBetaPacmanAgent & ExpectimaxPacmanAgent.

    You *do not* need to make any changes here, but you can if you want to
    add functionality to all your adversarial search agents.  Please do not
    remove anything, however.

    Note: this is an abstract class: one that should not be instantiated.  It's
    only partially specified, and designed to be extended.  Agent (game.py)
    is another abstract class.
    """

    def __init__(self, evalFn = 'scoreEvaluationFunction', depth = '2'):
        self.index = 0 # Pacman is always agent index 0
        self.evaluationFunction = util.lookup(evalFn, globals())
        self.depth = int(depth)

class MinimaxAgent(MultiAgentSearchAgent):
    """
    Your minimax agent (question 2)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action from the current gameState using self.depth
        and self.evaluationFunction.

        Here are some method calls that might be useful when implementing minimax.

        gameState.getLegalActions(agentIndex):
        Returns a list of legal actions for an agent
        agentIndex=0 means Pacman, ghosts are >= 1

        gameState.generateSuccessor(agentIndex, action):
        Returns the successor game state after an agent takes an action

        gameState.getNumAgents():
        Returns the total number of agents in the game

        gameState.isWin():
        Returns whether or not the game state is a winning state

        gameState.isLose():
        Returns whether or not the game state is a losing state
        """
        "*** YOUR CODE HERE ***"
        def minimax(state, depth, agentIndex):
            # Base Case: Terminal state or Max Depth reached
            if state.isWin() or state.isLose() or depth == self.depth:
                return self.evaluationFunction(state)

            numAgents = state.getNumAgents()
            nextAgent = (agentIndex + 1) % numAgents
            nextDepth = depth + (1 if nextAgent == 0 else 0)

            actions = state.getLegalActions(agentIndex)
            if not actions:
                return self.evaluationFunction(state)

            # Recursive step: Max for Pacman (0), Min for Ghosts (>=1)
            values = [minimax(state.generateSuccessor(agentIndex, action), nextDepth, nextAgent) for action in actions]
            
            return max(values) if agentIndex == 0 else min(values)

        # Top-level: Return the actual action that maximizes the minimax value
        actions = gameState.getLegalActions(0)
        return max(actions, key=lambda x: minimax(gameState.generateSuccessor(0, x), 0, 1))


class AlphaBetaAgent(MultiAgentSearchAgent):
    """
    Your minimax agent with alpha-beta pruning (question 3)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action using self.depth and self.evaluationFunction
        """
        "*** YOUR CODE HERE ***"
        def alphabeta(state, depth, agentIndex, alpha, beta):
            if state.isWin() or state.isLose() or depth == self.depth:
                return self.evaluationFunction(state)

            numAgents = state.getNumAgents()
            actions = state.getLegalActions(agentIndex)
            if not actions:
                return self.evaluationFunction(state)

            if agentIndex == 0:  # Pacman (Max)
                v = -float('inf')
                for action in actions:
                    v = max(v, alphabeta(state.generateSuccessor(agentIndex, action), depth, 1, alpha, beta))
                    if v > beta: return v
                    alpha = max(alpha, v)
                return v
            else:  # Ghost (Min)
                v = float('inf')
                nextAgent = (agentIndex + 1) % numAgents
                nextDepth = depth + (1 if nextAgent == 0 else 0)
                for action in actions:
                    v = min(v, alphabeta(state.generateSuccessor(agentIndex, action), nextDepth, nextAgent, alpha, beta))
                    if v < alpha: return v
                    beta = min(beta, v)
                return v

        # Top-level: Return the best action
        alpha = -float('inf')
        beta = float('inf')
        bestAction = None
        v = -float('inf')
        
        for action in gameState.getLegalActions(0):
            val = alphabeta(gameState.generateSuccessor(0, action), 0, 1, alpha, beta)
            if val > v:
                v = val
                bestAction = action
            if v > beta: return bestAction
            alpha = max(alpha, v)
            
        return bestAction


class ExpectimaxAgent(MultiAgentSearchAgent):
    """
      Your expectimax agent (question 4)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the expectimax action using self.depth and self.evaluationFunction

        All ghosts should be modeled as choosing uniformly at random from their
        legal moves.
        """
        "*** YOUR CODE HERE ***"
        def expectimax(state, depth, agentIndex):
            if state.isWin() or state.isLose() or depth == self.depth:
                return self.evaluationFunction(state)

            numAgents = state.getNumAgents()
            actions = state.getLegalActions(agentIndex)
            if not actions:
                return self.evaluationFunction(state)

            nextAgent = (agentIndex + 1) % numAgents
            nextDepth = depth + (1 if nextAgent == 0 else 0)

            # Recursive step
            values = [expectimax(state.generateSuccessor(agentIndex, action), nextDepth, nextAgent) for action in actions]
            
            if agentIndex == 0:  # Pacman (Max)
                return max(values)
            else:  # Ghost (Chance Node)
                return sum(values) / len(values)

        # Top-level: Return the action that maximizes the expected value
        actions = gameState.getLegalActions(0)
        return max(actions, key=lambda x: expectimax(gameState.generateSuccessor(0, x), 0, 1))


def betterEvaluationFunction(currentGameState: GameState):
    """
    Your extreme ghost-hunting, pellet-nabbing, food-gobbling, unstoppable
    evaluation function (question 5).

    DESCRIPTION: 
    This function starts with the game score and adds a bonus for the proximity of 
    the closest food pellet (1/distance). It penalizes being near active ghosts 
    while rewarding chasing scared ghosts. Finally, it subtracts penalties for 
    the total count of remaining food and capsules to keep Pacman moving.
    """
    "*** YOUR CODE HERE ***"
    pos = currentGameState.getPacmanPosition()
    food = currentGameState.getFood()
    ghostStates = currentGameState.getGhostStates()
    scaredTimes = [ghostState.scaredTimer for ghostState in ghostStates]

    score = currentGameState.getScore()

    # Food bonus
    foodList = food.asList()
    if foodList:
        minFoodDist = min([manhattanDistance(pos, f) for f in foodList])
        score += 1.0 / minFoodDist

    # Ghost behavior
    for i, ghost in enumerate(ghostStates):
        dist = manhattanDistance(pos, ghost.getPosition())
        if scaredTimes[i] > 0:
            # Reward chasing scared ghosts
            score += 10.0 / (dist + 1)
        else:
            # Penalize proximity to active ghosts
            if dist < 2:
                score -= 1000
            else:
                score -= 2.0 / (dist + 1)

    # Quantity penalty (encourage clearing the board)
    score -= 4 * len(foodList)
    score -= 20 * len(currentGameState.getCapsules())

    return score


# Abbreviation
better = betterEvaluationFunction
