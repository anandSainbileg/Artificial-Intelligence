'''class QLearningTable:
    def __init__(self, actions, learning_rate, reward_decay, e_greedy):
        self.actions = actions  # actions
        self.lr = learning_rate
        self.gamma = reward_decay
        self.epsilon = e_greedy
        self.q_table = pd.DataFrame(columns=self.actions, dtype=np.float64)
        self.step_count = 0  # record the steps in each episode before terminate
        self.new_state_index = 1  # for print the row index


    def choose_action(self, observation):
        self.check_state_exist(observation)
        # action selection
        #print('real using epi:', self.epsilon)
        if np.random.uniform() < (1- self.epsilon):

            # Q7.1 put your answer here; please take care about the indent

        else: 

            # Q7.2 Put your answer here; please take care about the indent

        return action
#===================================================
        """        
            # Choose your answer for Q7 from below (to complete the code).
        A):
            action = self.q_table.loc[observation, :]

        B):
            state_action = self.q_table.loc[observation, :]
            action = np.random.choice(state_action[state_action == np.max(state_action)].index)

        C):
            state_action = self.q_table.loc[observation, :]
            action = np.random.choice(state_action[state_action == np.min(state_action)].index)

        D):
            action = self.q_table.loc[observation, 2]

        E):
            action = np.random.choice(self.actions)
            """
#====================================================================================================

    def learn(self, s, a, r, s_):
        self.check_state_exist(s_)
        q_predict = self.q_table.loc[s, a]
        self.step_count += 1
        if s_ != 'terminal':
            q_target = r + self.gamma * self.q_table.loc[s_, :].max()  # next state is not terminal
        else:
            q_target = r  # next state is terminal
        self.q_table.loc[s, a] += self.lr * (q_target - q_predict)  # update
        #print('real using lr:',self.lr)
        return self.q_table, self.step_count

    def set_lr(self, decay):
        if self.lr > 0.00001:
            self.lr = decay * self.lr
        else:
            print('Learning rate is small enough and close to 0.')
        return self.lr

    def set_epsilon(self, decay):
        if self.epsilon > 0.00001 :
            self.epsilon = decay * self.epsilon
        else:
            print('epsilon is small enough and close to 0.')
        return self.epsilon

    def check_state_exist(self, state):
        if state not in self.q_table.index:
            # append new state to q table
            new_state_name = 'S' + str(self.new_state_index)
            print('Add a new state', new_state_name,' into the Q table')
            self.new_state_index += 1
            self.q_table = self.q_table.append(
                pd.Series(
                    [0]*len(self.actions),
                    index=self.q_table.columns,
                    name= state,
                )
            )'''